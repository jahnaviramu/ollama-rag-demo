"""
Quick Start RAG - Simple 5-minute setup
"""

from vector_store import VectorStoreManager, DocumentManager
from retrievers import DocumentRetriever
from rag_chain import RAGChain
from langchain_community.llms import Ollama


def main():
    print("\n" + "=" * 60)
    print("⚡ QUICK START RAG SYSTEM")
    print("=" * 60)
    
    # Step 1: Setup vector store
    print("\n1️⃣ Setting up vector store...")
    vs_manager = VectorStoreManager(persist_dir="./chroma_db")
    
    # Step 2: Add sample documents
    print("2️⃣ Adding sample documents...")
    sample_docs = DocumentManager.create_sample_documents()
    vs_manager.add_documents(sample_docs)
    
    # Step 3: Create retriever
    print("3️⃣ Creating retriever...")
    vectorstore = vs_manager.get_vectorstore()
    retriever = DocumentRetriever(vectorstore, k=3)
    
    # Step 4: Initialize LLM
    print("4️⃣ Initializing Ollama (tinyllama)...")
    llm = Ollama(model="tinyllama", temperature=0.7)
    
    # Step 5: Create RAG chain
    print("5️⃣ Creating RAG chain...")
    rag = RAGChain(retriever=retriever, llm=llm)
    
    print("\n" + "=" * 60)
    print("✅ RAG SYSTEM READY!")
    print("=" * 60)
    
    # Test queries
    test_queries = [
        "What is Python?",
        "Explain machine learning",
        "What is RAG and why is it useful?",
    ]
    
    print(f"\n🔍 Testing with {len(test_queries)} queries:\n")
    
    for query in test_queries:
        print(f"\n{'─' * 60}")
        print(f"Q: {query}")
        print(f"{'─' * 60}")
        
        result = rag.run(query)
        
        print(f"\n📚 Retrieved Context:")
        print(result["context"][:300] + "..." if len(result["context"]) > 300 else result["context"])
        
        print(f"\n💡 Answer:")
        print(result["answer"])
    
    print("\n" + "=" * 60)
    print("✨ QUICK START COMPLETE!")
    print("=" * 60)
    print("\n💡 Next steps:")
    print("  1. Modify DocumentManager.create_sample_documents() with your data")
    print("  2. Customize prompts in basic_prompts.py")
    print("  3. Try different models: 'neural-chat', 'mistral', etc.")
    print("  4. Run 'python rag_example.py' for full demo\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n📝 Make sure Ollama is running: ollama serve")
        import traceback
        traceback.print_exc()
