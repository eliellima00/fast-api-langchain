from pydantic import BaseModel
from typing import Any, Dict

class ChatRequest(BaseModel):
  """Request: mensagem + dados do cliente"""
  mensagem: str
  dados_cliente: Dict[str, Any]

class ChatResponse(BaseModel):
  """Response: resposta do LLM"""
  resposta: str
  sucesso: bool