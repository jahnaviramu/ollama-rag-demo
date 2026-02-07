"""
Custom Document RAG Example
Shows how to use your own documents instead of sample data
"""

from vector_store import VectorStoreManager, DocumentManager
from retrievers import DocumentRetriever
from rag_chain import RAGChain
from langchain_community.llms import Ollama
from langchain_core.documents import Document


def example_with_custom_texts():
    """Example 1: Using custom text strings."""
    print("=" * 60)
    print("EXAMPLE 1: Custom Text Strings")
    print("=" * 60)
    
    # Your custom documents
    custom_texts = [
        """Python is a versatile programming language used for web development, 
        data science, artificial intelligence, and automation. Its simple syntax 
        makes it ideal for beginners while being powerful enough for professionals.""",
        
        """Web development with Python can be done using frameworks like Django and Flask. 
        Django provides a full-featured framework with ORM, while Flask is lightweight 
        and flexible for custom solutions.""",
        
        """Machine Learning models can be built using libraries like scikit-learn, 
        TensorFlow, and PyTorch. These libraries provide pre-built algorithms and 
        tools for training and deploying ML models.""",
        
        """Data analysis in Python is facilitated by Pandas, NumPy, and Matplotlib. 
        These tools make it easy to load, transform, visualize, and analyze data 
        from various sources.""",
    ]
    
    # Setup
    vs_manager = VectorStoreManager(persist_dir="./chroma_custom")
    docs = DocumentManager.create_documents(custom_texts, source="custom_texts")
    vs_manager.add_documents(docs)
    
    # Create RAG
    vectorstore = vs_manager.get_vectorstore()
    retriever = DocumentRetriever(vectorstore, k=2)
    rag = RAGChain(retriever=retriever)
    
    # Test
    query = "What Python frameworks are available for web development?"
    result = rag.run(query, verbose=True)
    print("\n")


def example_from_file():
    """Example 2: Loading documents from files."""
    print("=" * 60)
    print("EXAMPLE 2: Loading from Files")
    print("=" * 60)
    
    # Simulating file reading
    import os
    
    documents_from_files = []
    
    # Example: If you have a documents folder
    # for filename in os.listdir("documents/"):
    #     with open(f"documents/{filename}", "r") as f:
    #         content = f.read()
    #         doc = Document(
    #             page_content=content,
    #             metadata={"source": filename}
    #         )
    #         documents_from_files.append(doc)
    
    # For demo, create sample
    sample_files = [
        "guide.txt",
        "tutorial.txt",
        "reference.txt"
    ]
    
    for filename in sample_files:
        doc = Document(
            page_content=f"This is content from {filename}. "
                        f"It contains important information about the topic.",
            metadata={"source": filename}
        )
        documents_from_files.append(doc)
    
    # Setup
    vs_manager = VectorStoreManager(persist_dir="./chroma_files")
    vs_manager.add_documents(documents_from_files)
    
    print(f"✅ Loaded {len(documents_from_files)} files")
    print("\n")


def example_with_metadata():
    """Example 3: Documents with rich metadata."""
    print("=" * 60)
    print("EXAMPLE 3: Rich Metadata")
    print("=" * 60)
    
    # Documents with metadata
    docs_with_metadata = [
        Document(
            page_content="Python 3.10 introduced pattern matching for better code organization.",
            metadata={
                "source": "python_docs",
                "version": "3.10",
                "category": "features",
                "date": "2023-01-01"
            }
        ),
        Document(
            page_content="FastAPI is a modern async web framework with automatic documentation.",
            metadata={
                "source": "fastapi_docs",
                "version": "0.100",
                "category": "framework",
                "date": "2023-06-01"
            }
        ),
        Document(
            page_content="Docker containers help package applications with all dependencies.",
            metadata={
                "source": "docker_docs",
                "category": "devops",
                "date": "2023-03-01"
            }
        ),
    ]
    
    # Setup
    vs_manager = VectorStoreManager(persist_dir="./chroma_metadata")
    
    # Add with metadata
    texts = [doc.page_content for doc in docs_with_metadata]
    metadatas = [doc.metadata for doc in docs_with_metadata]
    vs_manager.add_texts(texts, metadatas=metadatas)
    
    # Create RAG
    vectorstore = vs_manager.get_vectorstore()
    retriever = DocumentRetriever(vectorstore, k=2)
    rag = RAGChain(retriever=retriever)
    
    # Test
    query = "Tell me about web frameworks"
    result = rag.run(query, verbose=True)
    print("\n")


def example_batch_processing():
    """Example 4: Batch processing multiple queries."""
    print("=" * 60)
    print("EXAMPLE 4: Batch Processing")
    print("=" * 60)
    
    # Setup with custom docs
    custom_texts = [
        "Natural Language Processing (NLP) enables machines to understand human language.",
        "Computer Vision allows machines to interpret visual information from images.",
        "Deep Learning uses neural networks inspired by the brain's structure.",
        "Reinforcement Learning trains agents to make decisions through interaction.",
    ]
    
    vs_manager = VectorStoreManager(persist_dir="./chroma_batch")
    docs = DocumentManager.create_documents(custom_texts, source="ai_topics")
    vs_manager.add_documents(docs)
    
    # Create RAG
    vectorstore = vs_manager.get_vectorstore()
    retriever = DocumentRetriever(vectorstore, k=1)
    rag = RAGChain(retriever=retriever)
    
    # Batch queries
    queries = [
        "What is NLP?",
        "Tell me about computer vision",
        "Explain deep learning",
        "What is reinforcement learning?"
    ]
    
    print(f"Processing {len(queries)} queries in batch:\n")
    
    results = rag.run_batch(queries)
    
    for i, result in enumerate(results, 1):
        print(f"{i}. Q: {result['query']}")
        print(f"   A: {result['answer'][:100]}...\n")


def main():
    """Run all examples."""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 12 + "🎨 CUSTOM DOCUMENT RAG EXAMPLES 🎨" + " " * 11 + "║")
    print("╚" + "=" * 58 + "╝\n")
    
    try:
        example_with_custom_texts()
        example_from_file()
        example_with_metadata()
        example_batch_processing()
        
        print("\n" + "=" * 60)
        print("✅ ALL EXAMPLES COMPLETED!")
        print("=" * 60)
        print("\n📝 Key takeaways:")
        print("  • Use DocumentManager.create_documents() for text lists")
        print("  • Load from files and create Document objects")
        print("  • Add metadata for better filtering and context")
        print("  • Use batch processing for multiple queries")
        print("  • Each example uses a separate vector store\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
