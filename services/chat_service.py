from langchain_openai import ChatOpenAI
from langchain_core.prompts.chat import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.templates import TEMPLATE_CHAT
import json


class ChatService:
    """Serviço que processa mensagens com LangChain"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-4",
            temperature=0.3,
            max_tokens=2000
        )
        self.output_parser = StrOutputParser()
    
    def processar_mensagem(self, mensagem: str, dados_cliente: dict) -> str:        
        dados_formatados = json.dumps(dados_cliente, indent=2, ensure_ascii=False)
      
        prompt = ChatPromptTemplate.from_template(TEMPLATE_CHAT)
        
        # Pega o prompt, passa pro llm e passa pro output formatter
        chain = prompt | self.llm | self.output_parser
        
        resposta = chain.invoke({
            "mensagem": mensagem,
            "dados_cliente": dados_formatados
        })
        
        return resposta
    
    