# Lógica do RAG, LLM e Ferramentas (Tools)

import os
from unittest import loader
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tools import tool

load_dotenv()

# --- 1. CONFIGURAÇÃO DO RAG LOCAL ---
# Cria o banco de vetores se ele não existir

if not os.path.exists("./db_suporte"):
    # criar o arquivo 'manual_ti.txt' com procedimentos de TI
    with open("manual_ti.txt", "w", encoding="utf-8") as f:
        f.write("Procedimentos de TI...")

loader = TextLoader("manual_ti.txt", encoding="utf-8")
chunks = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=40).split_documents(loader.load())
Chroma.from_documents(chunks, OpenAIEmbeddings(), persist_directory="./db_suporte")

vector_store = Chroma(persist_directory="./db_suporte", embedding_function=OpenAIEmbeddings())
retriever = vector_store.as_retriever(search_kwargs={"k": 2})

# --- 2. CRIAÇÃO DAS TOOLS (FERRAMENTAS DO AGENTE) ---
@tool
def consultar_manual_ti(query: str) -> str:
    """Consulte esta ferramenta para buscar procedimentos de TI, como configuração de VPN, Wi-Fi e senhas."""
    docs = retriever.invoke(query)
    return "\n\n".join([doc.page_content for doc in docs])

@tool
def abrir_chamado_tecnico(descricao_problema: str) -> str:
    """Use esta ferramenta APENAS se o manual de TI não resolver o problema do usuário. Ela abre um chamado para o time humano."""
    # Aqui simularíamos uma gravação no banco de dados SQL ou envio de e-mail
    print(f"[LOG INTERNO] Chamado aberto no Jira: {descricao_problema}")
    return "Chamado técnico aberto com sucesso! Número do protocolo: #2026-XYZ. Um técnico entrará em contato."
tools = [consultar_manual_ti, abrir_chamado_tecnico]

# --- 3. INICIALIZAÇÃO DO AGENTE ---
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um assistente de TI interno de Inteligência Artificial. Seu objetivo é ajudar funcionários com problemas técnicos. "
               "Primeiro, sempre busque a solução usando a ferramenta 'consultar_manual_ti'. "
               "Se a resposta não estiver lá, use a ferramenta 'abrir_chamado_tecnico'."),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)