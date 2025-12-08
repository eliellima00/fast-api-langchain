from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models.schemas import ChatRequest, ChatResponse
from services.chat_service import ChatService
from services.excel_to_pydantic_list import ExcelToPydanticList
from dotenv import load_dotenv
import logging
from config import config
import json

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
load_dotenv()

app = FastAPI(
  title="Clientes ATTO Chat",
  description="API que processa perguntas sobre clientes usando LLM",
  version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

settings = config.Settings()
chat_service = ChatService()

@app.get("/")
async def root():
    return {"status": "online", "service": "Chat Clientes"}

@app.post("/chat", response_model=ChatResponse)
async def processar_chat(request: ChatRequest):
    """Rota principal: Recebe mensagem e dados, retorna resposta"""
    reservasClientes = ExcelToPydanticList('data/vw_reserva_pedidos.xlsx')
    json_saida = [r.model_dump() for r in reservasClientes]

    try: 
        logger.info(f"Mensagem recebida: {request.mensagem}") 

        resposta = chat_service.processar_mensagem(
            mensagem=request.mensagem,
            dados_cliente=json_saida,
        )

        logger.info("Resposta gerada com sucesso")

        return ChatResponse(resposta=resposta, sucesso=True)
    except Exception as e:
        logger.error(f"Erro: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))