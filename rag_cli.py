import os
import argparse
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.llms import Ollama
from langchain_ollama import OllamaEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA

# ---------------------------
# DOCUMENT INGEST FUNCTION
# ---------------------------
def ingest_documents(docs_path):
    print(f"[INFO] Loading documents from: {docs_path}")
    loader = DirectoryLoader(docs_path, glob="**/*.*", show_progress=True)
    documents = loader.load()

    print("[INFO] Splitting into chunks (size=500)...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(documents)

    print("[INFO] Generating embeddings with Ollama...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    print("[INFO] Saving FAISS vectorstore...")
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("faiss_index")

    print("[SUCCESS] Documents ingested and indexed!")

# ---------------------------
# QUERY FUNCTION
# ---------------------------
def query_knowledge_base(query):
    print("[INFO] Loading FAISS index...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    vectorstore = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

    llm = Ollama(model="llama3")
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=vectorstore.as_retriever())

    print("[INFO] Running query...")
    result = qa.run(query)
    print(f"\n[ANSWER] {result}")

# ---------------------------
# CLI HANDLER
# ---------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="RAG CLI Tool")
    parser.add_argument("command", choices=["ingest", "query"], help="Command to run")
    parser.add_argument("--docs", help="Path to documents folder")
    parser.add_argument("--question", help="Question for the knowledge base")

    args = parser.parse_args()

    if args.command == "ingest":
        if not args.docs:
            raise ValueError("Please provide --docs path for ingestion")
        ingest_documents(args.docs)

    elif args.command == "query":
        if not args.question:
            raise ValueError("Please provide --question for querying")
        query_knowledge_base(args.question)
