
import os
from langchain_community.embeddings import OllamaEmbeddings, HuggingFaceEmbeddings
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

from settings import OLLAMA_BASE_URL, EMBED_MODEL, USE_OLLAMA_EMBEDDINGS, CHROMA_DIR, PROJECT_ROOT

def get_embeddings():
    if USE_OLLAMA_EMBEDDINGS:
        return OllamaEmbeddings(base_url=OLLAMA_BASE_URL, model=EMBED_MODEL)
    else:
        return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def main():
    kb_dir = os.path.join(PROJECT_ROOT, "app", "kb")
    loader = DirectoryLoader(kb_dir, glob="**/*.md", loader_cls=TextLoader, show_progress=True, use_multithreading=True)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    splits = splitter.split_documents(docs)
    embeddings = get_embeddings()
    db = Chroma.from_documents(splits, embedding=embeddings, persist_directory=CHROMA_DIR)
    db.persist()
    print(f"Ingested {len(splits)} chunks into Chroma at {CHROMA_DIR}")

if __name__ == "__main__":
    main()
