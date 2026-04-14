import streamlit as st
import os
import json
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
VECTOR_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "vectorstore")


def carregar_documentos() -> list[str]:
    documentos = []
    for arquivo in os.listdir(DATA_DIR):
        if not arquivo.endswith(".json"):
            continue
        caminho = os.path.join(DATA_DIR, arquivo)
        with open(caminho, encoding="utf-8") as f:
            dado = json.load(f)
        conteudo = dado.get("conteudo", "").strip()
        url = dado.get("url", "")
        if len(conteudo) > 100:
            texto = f"Fonte: {url}\n\n{conteudo}"
            documentos.append(texto)
    print(f"{len(documentos)} documentos carregados.")
    return documentos


def criar_vectorstore(documentos: list[str]):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
    )
    chunks = splitter.create_documents(documentos)
    print(f"{len(chunks)} chunks criados.")

    print("Carregando modelo de embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )

    print("Criando vectorstore FAISS...")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    os.makedirs(VECTOR_DIR, exist_ok=True)
    vectorstore.save_local(VECTOR_DIR)
    print(f"Vectorstore salvo em: {VECTOR_DIR}")
    return vectorstore


@st.cache_resource
def carregar_vectorstore():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )
    vectorstore = FAISS.load_local(
        VECTOR_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )
    return vectorstore


def get_retriever():
    if os.path.exists(VECTOR_DIR):
        vectorstore = carregar_vectorstore()
    else:
        documentos = carregar_documentos()
        vectorstore = criar_vectorstore(documentos)
    return vectorstore.as_retriever(search_kwargs={"k": 6})


if __name__ == "__main__":
    documentos = carregar_documentos()
    criar_vectorstore(documentos)