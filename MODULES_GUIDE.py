"""
MODULE GUIDE - Overview of all components
"""

MODULES_GUIDE = """
╔════════════════════════════════════════════════════════════════════════════╗
║                         📚 MODULE GUIDE 📚                                 ║
║              Complete Overview of RAG System Components                    ║
╚════════════════════════════════════════════════════════════════════════════╝

📦 CORE MODULES:
═══════════════════════════════════════════════════════════════════════════════

1️⃣ basic_prompts.py
   ────────────────────────────────────────────────────────────────────────
   System prompts and templates for RAG
   
   Classes & Functions:
   • SYSTEM_PROMPT_RAG - Main RAG system prompt
   • SYSTEM_PROMPT_SUMMARIZE - Document summarization prompt
   • SYSTEM_PROMPT_QA - Question answering prompt
   • CONTEXT_TEMPLATE - RAG context template
   • QA_TEMPLATE - QA template
   • get_rag_prompt(context, question) - Generate RAG prompt
   • get_qa_prompt(context, question) - Generate QA prompt
   
   Usage:
   from basic_prompts import get_rag_prompt
   prompt = get_rag_prompt(context="...", question="What is RAG?")
   
   Customization:
   • Edit SYSTEM_PROMPT_RAG for different instructions
   • Modify CONTEXT_TEMPLATE for different formatting
   • Add your own prompts following the pattern

═══════════════════════════════════════════════════════════════════════════════

2️⃣ vector_store.py
   ────────────────────────────────────────────────────────────────────────
   Vector database management and document embedding
   
   Classes:
   
   VectorStoreManager
   • __init__(persist_dir) - Initialize with persistence path
   • add_documents(documents) - Add Document objects
   • add_texts(texts, metadatas) - Add text strings with metadata
   • split_documents(documents) - Split into chunks
   • get_vectorstore() - Get Chroma instance
   • clear() - Clear all vectors
   
   Properties:
   • vectorstore - Chroma instance
   • embeddings - HuggingFace embeddings model
   • persist_dir - Persistence directory
   
   DocumentManager
   • create_documents(texts, source) - Create Document objects
   • create_sample_documents() - Generate 5 sample documents
   
   Configuration:
   • chunk_size: 500 tokens (changeable)
   • chunk_overlap: 50 tokens (changeable)
   • embedding_model: all-MiniLM-L6-v2 (lightweight)
   
   Usage:
   from vector_store import VectorStoreManager, DocumentManager
   
   vs_mgr = VectorStoreManager("./chroma_db")
   docs = DocumentManager.create_sample_documents()
   vs_mgr.add_documents(docs)
   vectorstore = vs_mgr.get_vectorstore()

═══════════════════════════════════════════════════════════════════════════════

3️⃣ retrievers.py
   ────────────────────────────────────────────────────────────────────────
   Document retrieval strategies
   
   Classes:
   
   DocumentRetriever
   • __init__(vectorstore, k=3) - Initialize with vector store
   • retrieve(query) - Get top-k similar documents
   • retrieve_with_scores(query) - Get documents with scores
   
   MaximalMarginalRelevance (extends DocumentRetriever)
   • retrieve(query) - MMR retrieval for diversity
   
   ContextCompressor
   • format_docs(documents) - Join documents into text
   • limit_context(documents, max_chars) - Truncate context
   
   Usage:
   from retrievers import DocumentRetriever, MaximalMarginalRelevance
   
   # Basic retrieval
   retriever = DocumentRetriever(vectorstore, k=3)
   docs = retriever.retrieve("What is AI?")
   
   # Diverse retrieval
   mmr = MaximalMarginalRelevance(vectorstore, k=3)
   docs = mmr.retrieve("What is AI?")
   
   # With scores
   scored = retriever.retrieve_with_scores("What is AI?")
   for doc, score in scored:
       print(f"Score: {score:.4f}")

═══════════════════════════════════════════════════════════════════════════════

4️⃣ rag_chain.py
   ────────────────────────────────────────────────────────────────────────
   Complete RAG pipeline
   
   Classes:
   
   RAGChain
   • __init__(retriever, llm, model_name) - Initialize
   • retrieve(query) - Get documents
   • retrieve_with_scores(query) - Get scored documents
   • format_context(docs) - Convert to context string
   • generate_answer(context, query) - Generate with LLM
   • run(query, verbose) - Complete RAG pipeline
   • run_batch(queries, verbose) - Process multiple queries
   
   RAGBuilder
   • with_model(model_name) - Set model (fluent API)
   • with_llm(llm) - Set custom LLM
   • build() - Create RAGChain
   
   Usage:
   from rag_chain import RAGChain, RAGBuilder
   from langchain_community.llms import Ollama
   
   # Direct creation
   llm = Ollama(model="tinyllama")
   rag = RAGChain(retriever=retriever, llm=llm)
   
   # Using builder
   rag = (RAGBuilder(retriever)
          .with_model("neural-chat")
          .build())
   
   # Run RAG
   result = rag.run("Your question", verbose=True)
   print(result["answer"])
   
   # Batch processing
   results = rag.run_batch(["Q1", "Q2", "Q3"])

═══════════════════════════════════════════════════════════════════════════════


🎯 EXAMPLE SCRIPTS:
═══════════════════════════════════════════════════════════════════════════════

1️⃣ test_ollama.py
   ────────────────────────────────────────────────────────────────────────
   Verify Ollama connection and LLM functionality
   
   Run: python test_ollama.py
   
   Tests:
   • Ollama connection
   • LLM inference
   • Response quality
   
   Output: Sample responses from tinyllama

2️⃣ quickstart.py
   ────────────────────────────────────────────────────────────────────────
   5-minute setup demo
   
   Run: python quickstart.py
   
   Shows:
   • Vector store setup
   • Document addition
   • Retriever creation
   • Complete RAG pipeline
   • 3 test queries
   
   Duration: ~2-5 minutes

3️⃣ rag_example.py
   ────────────────────────────────────────────────────────────────────────
   Comprehensive demonstration of all components
   
   Run: python rag_example.py
   
   Demonstrates:
   • Vector store setup
   • Basic retriever
   • Retriever with scores
   • MMR retriever
   • Context compression
   • Complete RAG chain
   • RAG builder pattern
   
   Duration: ~5-10 minutes

4️⃣ custom_documents_example.py
   ────────────────────────────────────────────────────────────────────────
   How to use your own documents
   
   Run: python custom_documents_example.py
   
   Examples:
   • Custom text strings
   • Loading from files
   • Rich metadata
   • Batch processing
   
   Template for your data

5️⃣ SETUP_COMPLETE.py
   ────────────────────────────────────────────────────────────────────────
   Display setup summary (this file)
   
   Run: python SETUP_COMPLETE.py

═══════════════════════════════════════════════════════════════════════════════


🔄 DATA FLOW:
═══════════════════════════════════════════════════════════════════════════════

1. DOCUMENT INGESTION
   
   Your Documents
       ↓
   DocumentManager.create_documents()
       ↓
   VectorStoreManager.split_documents()  (chunking)
       ↓
   VectorStoreManager.add_documents()
       ↓
   HuggingFace Embeddings (embedding)
       ↓
   Chroma Vector Store (storage)

2. RETRIEVAL
   
   User Query
       ↓
   DocumentRetriever.retrieve()  (similarity search)
       ↓
   Similar Documents + Scores
       ↓
   ContextCompressor.format_docs()
       ↓
   Context String

3. GENERATION
   
   Context String + Query
       ↓
   basic_prompts.get_rag_prompt()  (formatting)
       ↓
   Ollama LLM (inference)
       ↓
   Answer
       ↓
   Return to User

═══════════════════════════════════════════════════════════════════════════════


🔧 KEY CONFIGURATION POINTS:
═══════════════════════════════════════════════════════════════════════════════

File: vector_store.py

  chunk_size=500
      Control document chunk size (larger = fewer chunks)
      
  chunk_overlap=50
      Context between chunks (larger = more overlap)
      
  model_name="sentence-transformers/all-MiniLM-L6-v2"
      Embedding model (lighter = faster)
      
File: retrievers.py

  k=3
      Number of documents to retrieve
      
  max_chars=2000
      Maximum context length
      
File: rag_chain.py

  model_name="tinyllama"
      LLM to use
      
  temperature=0.7
      LLM creativity (0.0=deterministic, 1.0=creative)

File: basic_prompts.py

  All prompt templates - customize for your domain

═══════════════════════════════════════════════════════════════════════════════


💡 TYPICAL WORKFLOW:
═══════════════════════════════════════════════════════════════════════════════

Step 1: Setup Once
  □ Initialize VectorStoreManager
  □ Add your documents
  □ Create retriever

Step 2: Query Loop
  □ User asks question
  □ RAGChain.retrieve() gets documents
  □ Format context
  □ LLM generates answer
  □ Return to user

Step 3: Optimization (as needed)
  □ Adjust chunk size
  □ Change retriever type
  □ Tune prompts
  □ Switch models

═══════════════════════════════════════════════════════════════════════════════


📊 CHOOSING RETRIEVAL STRATEGY:
═══════════════════════════════════════════════════════════════════════════════

Use DocumentRetriever when:
  ✓ You want fastest responses
  ✓ Speed matters more than diversity
  ✓ Your documents are very distinct

Use MaximalMarginalRelevance when:
  ✓ You want diverse results
  ✓ You want to cover different aspects
  ✓ You want to avoid redundancy
  ✓ You're asking complex questions

Use with_scores when:
  ✓ You want to see confidence levels
  ✓ You want to filter by threshold
  ✓ You're debugging retrieval quality

═══════════════════════════════════════════════════════════════════════════════


🎨 CUSTOMIZATION GUIDE:
═══════════════════════════════════════════════════════════════════════════════

TO ADD YOUR DOCUMENTS:

Option 1: Edit vector_store.py
  def create_sample_documents():
      sample_texts = [
          "Your document 1...",
          "Your document 2...",
      ]
      return DocumentManager.create_documents(sample_texts)

Option 2: Use custom_documents_example.py
  • Copy patterns from the file
  • Load from your data source
  • Add metadata if needed

Option 3: Load from file
  with open("document.txt") as f:
      text = f.read()
  docs = DocumentManager.create_documents([text])

TO CHANGE PROMPTS:

  Edit basic_prompts.py
  Change SYSTEM_PROMPT_RAG or templates
  
  SYSTEM_PROMPT_RAG = """Your custom instruction..."""
  CONTEXT_TEMPLATE = """Custom format with {context} and {question}"""

TO USE DIFFERENT MODEL:

  Option 1: Quick
  rag = RAGBuilder(retriever).with_model("neural-chat").build()
  
  Option 2: Direct
  llm = Ollama(model="mistral")
  rag = RAGChain(retriever=retriever, llm=llm)

═══════════════════════════════════════════════════════════════════════════════


✅ VERIFICATION CHECKLIST:
═══════════════════════════════════════════════════════════════════════════════

Before using in production:

□ Ollama is running: ollama serve
□ tinyllama is installed: ollama list
□ test_ollama.py passes: python test_ollama.py
□ quickstart.py works: python quickstart.py
□ Your documents are loaded
□ Retrieval returns relevant results
□ Generated answers make sense
□ Performance is acceptable

═══════════════════════════════════════════════════════════════════════════════


🚀 READY TO USE!
═══════════════════════════════════════════════════════════════════════════════

Your RAG system is complete and ready. Choose your entry point:

QUICK TEST (2 min)
  python test_ollama.py

QUICK DEMO (5 min)
  python quickstart.py

FULL DEMO (10 min)
  python rag_example.py

YOUR OWN DATA
  python custom_documents_example.py
  (then modify for your data)

═══════════════════════════════════════════════════════════════════════════════
"""

if __name__ == "__main__":
    print(MODULES_GUIDE)
