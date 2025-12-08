from pydantic import BaseModel
from typing import Any, Dict, Optional
import datetime

class ChatRequest(BaseModel):
  """Request: mensagem + dados do cliente"""
  mensagem: str
  # dados_cliente: Dict[str, Any]

class ChatResponse(BaseModel):
  """Response: resposta do LLM"""
  resposta: str
  sucesso: bool

class ReservaPedidos(BaseModel):
  """Modelo tipado para a planilha de reservas clientes"""
  pedido_id: str
  pedido_item_id: str
  pedido_erp: str
  sequencia_erp: str
  peneira: Optional[str] = None
  peneira_preferencial: Optional[str] = None
  tipo_pedido: str
  situcao_erp: str
  situcao_portal: str
  embalagem: str
  cliente: str
  cliente_grupo: str
  produto: str
  produto_erp: str
  tratamento: Optional[str] = None
  tratamento_erp: Optional[str] = None
  deposito: str
  demanda_plantha_sementes: Optional[str] = None
  demanda_kg: Optional[float] = None
  demanda_tradicional_qtd: Optional[str] = None
  recomendacao_plantio_enviada: Optional[str] = None
  ajuste: Optional[str] = None
  nao_firme: str
  grupo_pedido: str
  classe: Optional[str] = None
  linha: str
  espacamento: Optional[str] = None
  arremate: Optional[str] = None
  plantas_ha: Optional[str] = None
  plantas_metro: Optional[str] = None
  area: Optional[float] = None
  plantas_adicionais: Optional[str] = None
  campanha: str
  campanha_id: str
  empresa_id: str
  filial_id: str
  ano_comercial: str
  safra: str
  ano_safra: str
  tipo_entrega: str
  previsao_entrega: str
  cidade: str
  estado: str
  posicao_ctv: str
  posicao_gerente: str
  nome_ctv: Optional[str] = None
  campanha_transacao: str
  pedido_origem_id: Optional[str] = None
  grupo_compra: Optional[str] = None
  reservado_sementes: Optional[str] = None
  reservado_kgs: Optional[str] = None
  liberado_mudanca_linha: Optional[str] = None
  observacoes: Optional[str] = None
  item_origem_reserva_id: Optional[str] = None
  bf: Optional[str] = None

  model_config = {
    "populate_by_name": True,
    "alias_generator": lambda field_name: field_name.upper(),
    "extra": "ignore",
  }





