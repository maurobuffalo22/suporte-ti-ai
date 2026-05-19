# 🛠️ AI Support Agent - Sistema Inteligente de Suporte de TI com Advanced RAG

Este é um projeto de nível corporativo que implementa um **Agente de IA especializado em Suporte Técnico de TI**. O sistema utiliza a arquitetura **RAG (Retrieval-Augmented Generation)** para consultar documentos e manuais internos da empresa antes de responder ao usuário. Caso a base de conhecimento não possua a solução, o agente possui autonomia para invocar ferramentas externas (*Tools*) e abrir chamados técnicos automaticamente.

A aplicação expõe uma API REST robusta desenvolvida em **FastAPI**, validada com **Pydantic** e totalmente conteinerizada com **Docker**.

## 🚀 Arquitetura e Tecnologias Utilizadas

*   **Linguagem Principal:** Python 3.11 / 3.14
*   **Framework Web:** [FastAPI](https://tiangolo.com) (com documentação interativa via Swagger UI)
*   **Orquestração de IA:** [LangChain Classic](https://langchain.com) (Módulos de AgentExecutor e OpenAI Tools)
*   **Banco de Vetores:** [ChromaDB](https://trychroma.com) (Persistência e busca vetorial local por similaridade semântica)
*   **Modelo de Linguagem (LLM):** OpenAI GPT-4o-mini & Text-Embedding-3-Small
*   **Validação de Dados:** Pydantic V2
*   **Conteinerização:** Docker & Docker Compose

## 📌 Funcionalidades Principais

1.  **Pipeline RAG Semântico:** Ingestão autônoma do arquivo `manual_ti.txt`, divisão em pedaços (*chunks*) estruturados e indexação vetorial.
2.  **Tomada de Decisão Autônoma:** O Agente avalia se a resposta do RAG resolve o problema. Se não resolver (ex: "derrubei café no notebook"), ele executa a Tool `abrir_chamado_tecnico`.
3.  **Contrato de Dados Seguro:** Validação estrita de payloads HTTP de entrada e saída.

---

## 💻 Como Executar o Projeto Localmente

### Pré-requisitos
*   Python 3.11+ instalado
*   Uma chave de API da OpenAI (`OPENAI_API_KEY`)

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd suporte-ti-ai
   ```

2. **Configure suas Variáveis de Ambiente:**
   Crie um arquivo `.env` na raiz do projeto:
   ```env
   OPENAI_API_KEY=sk-seu-token-real-da-openai
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Inicie o servidor de desenvolvimento:**
   ```bash
   uvicorn main:app --reload
   ```

5. **Acesse a interface de testes:**
   Abra o seu navegador em: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🐳 Como Executar via Docker

Para rodar a aplicação isolada em um container sem instalar dependências locais:

1. **Construa a imagem Docker:**
   ```bash
   docker build -t suporte-ti-ai .
   ```

2. **Execute o container passando o arquivo de ambiente:**
   ```bash
   docker run -p 8000:8000 --env-file .env suporte-ti-ai
   ```
