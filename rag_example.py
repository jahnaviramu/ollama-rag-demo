"""
Complete RAG Example - Demonstrates all components
Run this to see RAG in action
"""

from vector_store import VectorStoreManager, DocumentManager
from retrievers import DocumentRetriever, MaximalMarginalRelevance, ContextCompressor
from rag_chain import RAGChain, RAGBuilder
from langchain_community.llms import Ollama


def setup_vector_store():
    """Setup vector store with sample documents."""
    print("=" * 60)
    print("SETTING UP VECTOR STORE")
    print("=" * 60)
    
    # Initialize vector store
    vs_manager = VectorStoreManager(persist_dir="./chroma_db")
    
    # Create sample documents
    sample_docs = DocumentManager.create_sample_documents()
    print(f"\n✅ Created {len(sample_docs)} sample documents")
    
    # Split documents
    split_docs = vs_manager.split_documents(sample_docs)
    
    # Add to vector store
    vs_manager.add_documents(split_docs)
    
    return vs_manager


def demonstrate_retrievers(vs_manager: VectorStoreManager):
    """Demonstrate different retrieval strategies."""
    print("\n" + "=" * 60)
    print("DEMONSTRATING RETRIEVERS")
    print("=" * 60)
    
    vectorstore = vs_manager.get_vectorstore()
    
    # Basic retriever
    print("\n1️⃣ BASIC SIMILARITY RETRIEVER")
    print("-" * 60)
    basic_retriever = DocumentRetriever(vectorstore, k=3)
    
    query = "What is RAG and how does it work?"
    docs = basic_retriever.retrieve(query)
    print(f"Query: {query}")
    print(f"Retrieved {len(docs)} documents:")
    for i, doc in enumerate(docs, 1):
        print(f"\n  Document {i}: {doc.page_content[:100]}...")
    
    # Retriever with scores
    print("\n\n2️⃣ RETRIEVER WITH RELEVANCE SCORES")
    print("-" * 60)
    docs_with_scores = basic_retriever.retrieve_with_scores(query)
    print(f"Query: {query}")
    print("Retrieved documents with scores:")
    for i, (doc, score) in enumerate(docs_with_scores, 1):
        print(f"\n  Document {i} (score: {score:.4f}): {doc.page_content[:80]}...")
    
    # MMR Retriever
    print("\n\n3️⃣ MAXIMAL MARGINAL RELEVANCE (MMR) RETRIEVER")
    print("-" * 60)
    mmr_retriever = MaximalMarginalRelevance(vectorstore, k=3)
    mmr_docs = mmr_retriever.retrieve(query)
    print(f"Query: {query}")
    print(f"Retrieved {len(mmr_docs)} diverse documents (using MMR):")
    for i, doc in enumerate(mmr_docs, 1):
        print(f"\n  Document {i}: {doc.page_content[:100]}...")
    
    return basic_retriever


def demonstrate_context_compression(retriever: DocumentRetriever):
    """Demonstrate context compression techniques."""
    print("\n" + "=" * 60)
    print("DEMONSTRATING CONTEXT COMPRESSION")
    print("=" * 60)
    
    query = "Tell me about machine learning"
    docs = retriever.retrieve(query)
    
    print(f"\nQuery: {query}")
    
    # Format docs
    print("\n1️⃣ FORMATTED CONTEXT")
    print("-" * 60)
    formatted = ContextCompressor.format_docs(docs)
    print(formatted[:300] + "...")
    
    # Limited context
    print("\n\n2️⃣ LIMITED CONTEXT (max 1000 chars)")
    print("-" * 60)
    limited = ContextCompressor.limit_context(docs, max_chars=1000)
    print(limited)


def demonstrate_rag_chain(vs_manager: VectorStoreManager):
    """Demonstrate complete RAG chain."""
    print("\n" + "=" * 60)
    print("DEMONSTRATING RAG CHAIN")
    print("=" * 60)
    
    vectorstore = vs_manager.get_vectorstore()
    retriever = DocumentRetriever(vectorstore, k=3)
    
    # Initialize LLM with tinyllama (smallest model)
    print("\n🤖 Initializing Ollama with tinyllama model...")
    llm = Ollama(model="tinyllama", temperature=0.7)
    
    # Build RAG chain
    rag = RAGChain(retriever=retriever, llm=llm)
    
    # Test queries
    test_queries = [
        "What is Python?",
        "Explain machine learning briefly",
        "What is RAG?",
    ]
    
    print(f"\n✅ RAG Chain initialized. Testing with {len(test_queries)} queries...\n")
    
    for query in test_queries:
        print("\n" + "=" * 60)
        result = rag.run(query, verbose=True)
        print("=" * 60)


def demonstrate_rag_builder():
    """Demonstrate RAG builder pattern."""
    print("\n" + "=" * 60)
    print("DEMONSTRATING RAG BUILDER")
    print("=" * 60)
    
    # Setup
    vs_manager = VectorStoreManager(persist_dir="./chroma_db")
    vectorstore = vs_manager.get_vectorstore()
    retriever = DocumentRetriever(vectorstore, k=3)
    
    # Build using builder pattern
    print("\n📦 Building RAG chain using builder pattern...")
    
    rag = (RAGBuilder(retriever)
           .with_model("tinyllama")
           .build())
    
    print("✅ RAG chain built successfully!")
    
    # Test
    query = "What are vector embeddings?"
    result = rag.run(query, verbose=True)


def main():
    """Run all demonstrations."""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "🚀 COMPLETE RAG SYSTEM DEMO 🚀" + " " * 13 + "║")
    print("╚" + "=" * 58 + "╝")
    
    try:
        # Setup
        vs_manager = setup_vector_store()
        
        # Demonstrate retrievers
        retriever = demonstrate_retrievers(vs_manager)
        
        # Demonstrate context compression
        demonstrate_context_compression(retriever)
        
        # Demonstrate RAG chain
        demonstrate_rag_chain(vs_manager)
        
        # Demonstrate builder
        demonstrate_rag_builder()
        
        print("\n" + "=" * 60)
        print("✅ DEMO COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\n📚 You can now use RAG for your own documents!")
        print("💡 Modify create_sample_documents() to use your own data")
        print("🔧 Customize models, retrieval, and prompts as needed\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n📝 Make sure Ollama is running: ollama serve")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
