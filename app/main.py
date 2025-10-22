from fastapi import FastAPI
from pydantic import BaseModel
import sys
import os
from dotenv import load_dotenv

load_dotenv()

# LLM v3
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from LLM_v3 import generar_respuesta
from rag_pipeline import get_relevant_context

app = FastAPI()

# Endpint para el api
@app.get("/api/saludo")
async def saludo(nombre: str = "Mundo"):
    return {"mensaje": f"Hola, {nombre}!"}

# Peticion chat
class ChatRequest(BaseModel):
    pregunta: str

# endpoint chatpoint
@app.post("/api/chat")
async def chat_endpoint(data: ChatRequest):
    # Obtener contexto relevante usando RAG
    context = get_relevant_context(data.pregunta, top_k=3)
    respuesta = generar_respuesta(data.pregunta, context=context)
    return {"respuesta": respuesta}
