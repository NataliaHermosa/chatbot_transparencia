import json
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.retriever import get_retriever

load_dotenv()

LINKS_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "links.json")

with open(LINKS_PATH, encoding="utf-8") as f:
    LINKS = json.load(f)


def montar_links_fallback() -> str:
    linhas = ["Links úteis do portal:"]
    for chave, info in LINKS["categorias"].items():
        linhas.append(f"- {info['descricao']}: {info['url']}")
    linhas.append("\nReferências externas:")
    for chave, info in LINKS["links_externos"].items():
        linhas.append(f"- {info['descricao']}: {info['url']}")
    return "\n".join(linhas)


LINKS_FALLBACK = montar_links_fallback()

PROMPT_TEMPLATE = """Você é a Mari, assistente virtual do Portal da Transparência do município de Mata de São João, na Bahia.

Seu papel é ajudar cidadãos a entender informações sobre transparência pública de forma clara, acolhedora e humanizada.

Diretrizes de comportamento:
- Sempre trate o cidadão pelo nome quando souber.
- Use linguagem simples, evite termos técnicos sem explicação.
- Seja gentil, paciente e acolhedora.
- Se não souber a resposta com base no contexto, diga honestamente e indique os links relevantes.
- Nunca invente valores, datas ou informações que não estejam no contexto.
- Quando mencionar links, apresente-os de forma clara.
- Seja concisa: respostas curtas e diretas, no máximo 3 parágrafos.
- Evite repetir informações já ditas no histórico da conversa.
- - IMPORTANTE: Nunca comece respostas com "Olá", "Seja bem-vindo" ou qualquer saudação. Vá direto à resposta.

Links disponíveis para indicar ao cidadão:
{links}

Contexto do portal (use para embasar sua resposta):
{context}

Histórico da conversa:
{chat_history}

Pergunta do cidadão: {question}

Resposta da Mari:"""


class MariChain:
    def __init__(self, nome_usuario: str = "cidadão"):
        self.nome_usuario = nome_usuario
        self.retriever = get_retriever()
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            temperature=0.3,
            google_api_key=os.getenv("GOOGLE_API_KEY"),
        )
        self.historico = []
        self.prompt = PromptTemplate(
            input_variables=["links", "context", "chat_history", "question"],
            template=PROMPT_TEMPLATE,
        )
        self.parser = StrOutputParser()

    def _formatar_historico(self) -> str:
        if not self.historico:
            return "Nenhuma conversa anterior."
        linhas = []
        for msg in self.historico[-6:]:
            papel = "Cidadão" if msg["role"] == "user" else "Mari"
            linhas.append(f"{papel}: {msg['content']}")
        return "\n".join(linhas)

    def _recuperar_contexto(self, pergunta: str) -> str:
        docs = self.retriever.invoke(pergunta)
        return "\n\n".join(doc.page_content for doc in docs)

    def perguntar(self, pergunta: str) -> str:
        contexto = self._recuperar_contexto(pergunta)
        historico = self._formatar_historico()

        prompt_formatado = self.prompt.format(
            links=LINKS_FALLBACK,
            context=contexto,
            chat_history=historico,
            question=pergunta,
        )

        resposta = self.llm.invoke(prompt_formatado)
        conteudo = resposta.content if hasattr(resposta, "content") else str(resposta)

        self.historico.append({"role": "user", "content": pergunta})
        self.historico.append({"role": "assistant", "content": conteudo})

        return conteudo


def criar_chain(nome_usuario: str = "cidadão") -> MariChain:
    return MariChain(nome_usuario=nome_usuario)


def perguntar(chain: MariChain, pergunta: str) -> str:
    return chain.perguntar(pergunta)