🧠 RAG CLI Tool

A Retrieval-Augmented Generation (RAG) command-line application using LangChain and Ollama for document ingestion and querying.

This tool allows you to:

Ingest documents (TXT, PDF, DOCX, etc.) into a local vector store using FAISS.

Query those documents using a local or remote LLM for contextual answers.

📂 Project Structure
project/
│
├── rag_cli.py        # Main CLI script for ingesting and querying
├── sample_docs/      # Example documents to ingest
├── faiss_index/      # Auto-created FAISS vector store
└── README.md         # Documentation

⚙️ How It Works
RAG Flow

Ingest

Load files from --docs directory.

Split them into chunks (default: 500 tokens).

Generate embeddings for each chunk using Ollama.

Store embeddings locally using FAISS.

Query

Load the FAISS vector store.

Search for top matching chunks (semantic search).

Pass retrieved chunks to the LLM with your query.

Get a concise, context-aware answer.

🛠 Installation (--only if you want ot use it)
1. Clone the repo
git clone https://github.com/yourusername/rag-cli.git
cd rag-cli

2. Create a virtual environment (optional but recommended)
conda create -n rag_env python=3.10
conda activate rag_env

3. Install dependencies
pip install -U langchain-community langchain-ollama faiss-cpu unstructured pypdf python-docx


Note:

unstructured is required for parsing TXT, PDF, and DOCX files.

faiss-cpu stores embeddings locally.

langchain-ollama is the updated Ollama integration.

📜 Usage
1. Ingest Documents
python rag_cli.py ingest --docs ./sample_docs


Reads files from sample_docs/

Splits into chunks

Generates embeddings

Saves them into faiss_index/

2. Query the Documents
python rag_cli.py query --question "What is Python list comprehension?"


Example output:

[INFO] Searching in FAISS index...
Answer: List comprehension is a concise way to create lists in Python...
Source: python_tips.txt

🔍 CLI Arguments
Command	Argument	Description	Example
ingest	--docs <path>	Path to folder containing documents	--docs ./sample_docs
query	--question <str>	The query/question to ask the documents	--question "Explain FAISS"
🧩 Code Walkthrough (rag_cli.py)
1. Imports
from langchain_community.document_loaders import DirectoryLoader
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS


DirectoryLoader: Loads files from a directory.

OllamaEmbeddings: Generates embeddings using Ollama.

FAISS: Stores and retrieves embeddings.

2. Document Ingestion
loader = DirectoryLoader(docs_path, glob="**/*.txt", loader_cls=UnstructuredFileLoader)
documents = loader.load()


Loads all .txt (and possibly PDF/DOCX) files.

Uses Unstructured loader to handle multiple file types.

3. Chunk Splitting
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = text_splitter.split_documents(documents)


Splits documents into smaller pieces for better embedding quality.

4. Embedding & Storage
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = FAISS.from_documents(docs, embeddings)
vectorstore.save_local("faiss_index")


Creates embeddings with Ollama.

Stores them in a FAISS vector database locally.

5. Querying
vectorstore = FAISS.load_local("faiss_index", embeddings)
docs = vectorstore.similarity_search(query, k=3)


Loads FAISS index.

Finds top k matching chunks for your question.

6. LLM Response
llm = Ollama(model="llama3")
response = llm.invoke(f"Answer the following using the context: {context}")


Sends context + question to the LLM.

Returns the answer.

📝 Example Session
# Step 1: Ingest documents
python rag_cli.py ingest --docs ./sample_docs

# Step 2: Ask questions
python rag_cli.py query --question "Explain FAISS in RAG"


Output:

[INFO] Searching in FAISS index...
Answer: FAISS is a library for efficient similarity search...
Source: rag_intro.pdf

⚠️ Common Errors & Fixes
Error	Fix
ModuleNotFoundError: No module named 'unstructured'	Run pip install unstructured
ImportError: cannot import name 'Ollama'	Install and use langchain-ollama package
libmagic is unavailable	Optional, install python-magic for better file detection
🚀 Future Improvements

Auto-ingest when FAISS index is missing during query.

Pretty-print answers with markdown formatting.

Support for images and OCR text extraction.

