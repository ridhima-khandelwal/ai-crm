from typing import List, Optional
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA, ConversationalRetrievalChain
from langchain_core.messages import HumanMessage
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.memory import ConversationBufferMemory

from .settings import (
    OLLAMA_BASE_URL,
    LLM_MODEL,
    EMBED_MODEL,
    USE_OLLAMA_EMBEDDINGS,
    CHROMA_DIR,
    PROJECT_ROOT,
)

def get_llm():
    return OllamaLLM(model=LLM_MODEL, base_url=OLLAMA_BASE_URL, temperature=0.2)

def get_embeddings():
    if USE_OLLAMA_EMBEDDINGS:
        return OllamaEmbeddings(base_url=OLLAMA_BASE_URL, model=EMBED_MODEL)
    else:
        return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def get_retriever():
    embeddings = get_embeddings()
    vectordb = Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)
    return vectordb.as_retriever(search_kwargs={"k": 6})

def load_system_prompt() -> str:
    import os
    path = os.path.join(PROJECT_ROOT, "app", "prompts", "system.md")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def run_generation(domain: str, entities: Optional[List[str]] = None, features: Optional[List[str]] = None) -> str:
    entities = entities or []
    features = features or ["CRUD", "Search", "Pagination"]
    llm = get_llm()
    system_prompt = load_system_prompt()

    query_text = f"""
{system_prompt}

Generate a CRM for the domain '{domain}'.
Entities: {', '.join(entities)}.
Features: {', '.join(features)}.
"""
    response = llm.invoke(query_text)
    return response["result"]

def get_conversational_chain():
    llm = get_llm()
    retriever = get_retriever()
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    system_prompt = load_system_prompt()

    prompt_template = PromptTemplate(
        template=f"""{system_prompt}
            Chat history:
            {{chat_history}}

            Context from knowledge base:
            {{context}}

            User input:
            {{query}}""",
        input_variables=["chat_history", "context", "query"]
    )

    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        combine_docs_chain_kwargs={"prompt": prompt_template}
    )
    return chain