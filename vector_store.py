"""
Vector Store Setup for RAG
Handles embedding and vector storage with Chroma
"""

import os
from typing import List
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class VectorStoreManager:
    """Manages vector store creation and document storage."""
    
    def __init__(self, persist_dir: str = "./chroma_db"):
        """
        Initialize vector store manager.
        
        Args:
            persist_dir: Directory to persist vector store
        """
        self.persist_dir = persist_dir
        os.makedirs(persist_dir, exist_ok=True)
        
        # Use lightweight HuggingFace embeddings
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"  # Smallest model
        )
        
        # Initialize or load vector store
        self.vectorstore = Chroma(
            persist_directory=persist_dir,
            embedding_function=self.embeddings
        )
    
    def add_documents(self, documents: List[Document]) -> None:
        """
        Add documents to vector store.
        
        Args:
            documents: List of documents to add
        """
        self.vectorstore.add_documents(documents)
        print(f"Added {len(documents)} documents to vector store")
    
    def add_texts(self, texts: List[str], metadatas: List[dict] = None) -> None:
        """
        Add texts to vector store.
        
        Args:
            texts: List of text strings
            metadatas: Optional metadata for each text
        """
        self.vectorstore.add_texts(texts, metadatas=metadatas)
        print(f"Added {len(texts)} texts to vector store")
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into chunks for better retrieval.
        
        Args:
            documents: List of documents
            
        Returns:
            List of split documents
        """
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,  # Small chunks for better retrieval
            chunk_overlap=50,
            separators=["\n\n", "\n", ".", " ", ""]
        )
        
        split_docs = splitter.split_documents(documents)
        print(f"Split {len(documents)} documents into {len(split_docs)} chunks")
        return split_docs
    
    def get_vectorstore(self) -> Chroma:
        """Get the vector store instance."""
        return self.vectorstore
    
    def clear(self) -> None:
        """Clear the vector store."""
        self.vectorstore.delete_collection()
        print("Vector store cleared")


class DocumentManager:
    """Helper for creating documents from various sources."""
    
    @staticmethod
    def create_documents(texts: List[str], source: str = "text") -> List[Document]:
        """
        Create documents from texts.
        
        Args:
            texts: List of text strings
            source: Source identifier
            
        Returns:
            List of Document objects
        """
        documents = []
        for i, text in enumerate(texts):
            doc = Document(
                page_content=text,
                metadata={"source": source, "index": i}
            )
            documents.append(doc)
        return documents
    
    @staticmethod
    def create_sample_documents() -> List[Document]:
        """Create sample documents for testing."""
        sample_texts = [
            "Python is a high-level, interpreted programming language known for its simplicity and readability. "
            "It supports multiple programming paradigms and has a comprehensive standard library.",
            
            "Machine Learning is a subset of Artificial Intelligence that enables systems to learn and improve from experience. "
            "It uses algorithms and statistical models to identify patterns in data.",
            
            "Retrieval-Augmented Generation (RAG) combines information retrieval with language generation. "
            "It retrieves relevant documents and uses them as context for generating accurate responses.",
            
            "Vector embeddings are numerical representations of text in multi-dimensional space. "
            "Similar texts have similar embeddings, enabling semantic search.",
            
            "Chroma is a vector database designed for building AI applications with embeddings. "
            "It provides fast similarity search and supports various embedding models."
        ]
        return DocumentManager.create_documents(sample_texts, source="sample")
