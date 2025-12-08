from langchain_openai import ChatOpenAI
from langchain_core.prompts.chat import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.templates import TEMPLATE_CHAT
import json


class ChatService:
    """Serviço que processa mensagens com LangChain"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-5",
            temperature=0.3,
        )
        self.output_parser = StrOutputParser()
    
    def processar_mensagem(self, mensagem: str, dados_cliente: dict) -> str:        
        prompt = ChatPromptTemplate.from_template(TEMPLATE_CHAT)

        dados_json_str = json.dumps(dados_cliente, indent=2, ensure_ascii=False)

        chain = prompt | self.llm | self.output_parser

        resposta = chain.invoke({
            "mensagem": mensagem,
            "dados_cliente": dados_json_str
        })
        
        return resposta
    
    