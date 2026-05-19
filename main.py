# Inicialização do FastAPI e Rotas

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import agent_executor

app = FastAPI(title="Suporte Técnico Inteligente - AI Engine", version="1.0.0")

# Validação do formato dos dados que a API vai receber
class ChatRequest(BaseModel):
    mensagem: str

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "AI Support Agent"}

@app.post("/chat")
def chat_com_suporte(request: ChatRequest):
    try:
        # 2. Aqui usamos request.mensagem (combinando exatamente com a classe acima)
        resposta_agente = agent_executor.invoke({"input": request.mensagem})
        
        output_final = resposta_agente.get("output") or resposta_agente.get("result") or str(resposta_agente)
        
        return {
            "usuario": request.mensagem,
            "resposta_ia": output_final
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    if __name__ == "__main__":
        import uvicorn
        uvicorn.run("main.py", host="0.0.0.0", port=8000, reload=True)
