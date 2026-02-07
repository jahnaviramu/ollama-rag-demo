Ollama RAG System Setup Guide
📋 Overview
This project sets up a complete Retrieval-Augmented Generation (RAG) system using:

Ollama - Local LLM inference

LangChain - LLM orchestration

Chroma - Vector database

Sentence-Transformers - Embeddings

🚀 Quick Start
1. Install Ollama
Download from https://ollama.ai

Install and run: ollama serve

2. Pull the Smallest Model (tinyllama)
bash
Copy code
ollama pull tinyllama
3. Test Connection
bash
Copy code
python test_ollama.py
4. Run Complete RAG Demo
bash
Copy code
python rag_example.py
📁 Project Structure
Core Modules
vector_store.py
VectorStoreManager: Manages Chroma vector store

Add documents and texts

Split documents for better retrieval

Persist embeddings

DocumentManager: Create documents from various sources

Sample document generator

Batch document creation

retrievers.py
DocumentRetriever: Basic similarity search

retrieve() - Get top-k similar documents

retrieve_with_scores() - Get scores with results

MaximalMarginalRelevance: Diverse retrieval

Balances relevance and diversity

Reduces redundancy

ContextCompressor: Format and compress context

format_docs() - Join documents

limit_context() - Max character limit

rag_chain.py
RAGChain: Complete RAG pipeline

Retrieve relevant documents

Format context

Generate answers with LLM

Batch query processing

RAGBuilder: Builder pattern for easy setup

basic_prompts.py
System prompts for RAG

Context templates

QA templates

Helper functions

rag_example.py
Complete working example

Demonstrates all components

Test queries and outputs

test_ollama.py
Verify Ollama is running

Test LLM connection

💻 Usage Examples
Basic Setup
python
Copy code
from vector_store import VectorStoreManager, DocumentManager
from retrievers import DocumentRetriever
from rag_chain import RAGChain
from langchain_community.llms import Ollama

# Initialize
vs_manager = VectorStoreManager()
sample_docs = DocumentManager.create_sample_documents()
vs_manager.add_documents(sample_docs)

# Create retriever
vectorstore = vs_manager.get_vectorstore()
retriever = DocumentRetriever(vectorstore, k=3)

# Create RAG chain
rag = RAGChain(retriever=retriever, llm=Ollama(model="tinyllama"))

# Ask questions
result = rag.run("What is RAG?", verbose=True)
print(result["answer"])
Using Builder Pattern
python
Copy code
from rag_chain import RAGBuilder

rag = (RAGBuilder(retriever)
       .with_model("tinyllama")
       .build())

result = rag.run("Your question here")
Batch Processing
python
Copy code
queries = [
    "What is machine learning?",
    "Explain embeddings",
    "What is RAG?"
]

results = rag.run_batch(queries, verbose=True)
Different Retrieval Strategies
python
Copy code
from retrievers import MaximalMarginalRelevance

# Basic similarity
basic = DocumentRetriever(vectorstore, k=3)
docs = basic.retrieve("query")

# Maximal Marginal Relevance (more diverse)
mmr = MaximalMarginalRelevance(vectorstore, k=3)
docs = mmr.retrieve("query")

# With scores
docs_with_scores = basic.retrieve_with_scores("query")
🎯 Models Available
tinyllama (recommended for testing)

Smallest, fastest

~13B parameters

Good for quick testing

neural-chat (if you want better quality)

Larger model

Better responses

More resource intensive

Pull models:

bash
Copy code
ollama pull tinyllama
ollama pull neural-chat
📝 Customization Guide
1. Use Your Own Documents
Replace create_sample_documents():

python
Copy code
from vector_store import DocumentManager

your_texts = [
    "Your document 1...",
    "Your document 2...",
    # ...
]

docs = DocumentManager.create_documents(your_texts, source="my_docs")
vs_manager.add_documents(docs)
2. Customize Prompts
Edit basic_prompts.py:

python
Copy code
SYSTEM_PROMPT_RAG = "Your custom system prompt..."

CONTEXT_TEMPLATE = "Your custom template with {context} and {question}"
3. Change Model
python
Copy code
rag = RAGBuilder(retriever).with_model("neural-chat").build()
4. Adjust Retrieval
python
Copy code
# More documents
retriever = DocumentRetriever(vectorstore, k=5)

# Different embedding model
from vector_store import VectorStoreManager
vs = VectorStoreManager()
vs.embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)
⚙️ Configuration
Chunk Size
In vector_store.py:

python
Copy code
chunk_size=500      # Smaller = more granular retrieval
chunk_overlap=50    # Context between chunks
Retrieval Count
python
Copy code
k=3  # Number of documents to retrieve
Context Limit
python
Copy code
max_chars=2000  # Maximum context length
Model Temperature
python
Copy code
llm = Ollama(model="tinyllama", temperature=0.7)
# 0.0 = deterministic, 1.0 = creative
🔧 Troubleshooting
Ollama Not Running
bash
Copy code
# Make sure Ollama process is running
ollama serve

# In another terminal, check:
ollama list
Model Not Found
bash
Copy code
# Pull the model
ollama pull tinyllama
Slow Responses
Use smaller model: tinyllama

Reduce chunk size

Reduce k (documents to retrieve)

Out of Memory
Use smaller model

Reduce batch size

Use embedding model: all-MiniLM-L6-v2 (already set)

📚 Learning Resources
LangChain Docs

Ollama

Chroma Docs

RAG Pattern

✨ Next Steps
Test connection: python test_ollama.py

Run demo: python rag_example.py

Add your own documents

Customize prompts

Build your RAG application!