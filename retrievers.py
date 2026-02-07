"""
Retrievers for RAG System
Implements different retrieval strategies
"""

from typing import List, Tuple
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document


class DocumentRetriever:
    """Base document retriever using vector similarity search."""
    
    def __init__(self, vectorstore: Chroma, k: int = 3):
        """
        Initialize retriever.
        
        Args:
            vectorstore: Chroma vector store instance
            k: Number of documents to retrieve
        """
        self.vectorstore = vectorstore
        self.k = k
    
    def retrieve(self, query: str) -> List[Document]:
        """
        Retrieve documents using similarity search.
        
        Args:
            query: Query string
            
        Returns:
            List of relevant documents
        """
        docs = self.vectorstore.similarity_search(query, k=self.k)
        return docs
    
    def retrieve_with_scores(self, query: str) -> List[Tuple[Document, float]]:
        """
        Retrieve documents with similarity scores.
        
        Args:
            query: Query string
            
        Returns:
            List of (document, score) tuples
        """
        docs_with_scores = self.vectorstore.similarity_search_with_score(query, k=self.k)
        return docs_with_scores


class MaximalMarginalRelevance(DocumentRetriever):
    """Retriever using Maximal Marginal Relevance (MMR) for diversity."""
    
    def retrieve(self, query: str) -> List[Document]:
        """
        Retrieve documents using MMR to balance relevance and diversity.
        
        Args:
            query: Query string
            
        Returns:
            List of diverse relevant documents
        """
        docs = self.vectorstore.max_marginal_relevance_search(query, k=self.k)
        return docs


class ContextCompressor:
    """Compress and refine retrieved context."""
    
    @staticmethod
    def format_docs(docs: List[Document]) -> str:
        """
        Format documents into a single context string.
        
        Args:
            docs: List of documents
            
        Returns:
            Formatted context string
        """
        return "\n\n".join(
            f"Document {i+1}:\n{doc.page_content}"
            for i, doc in enumerate(docs)
        )
    
    @staticmethod
    def limit_context(docs: List[Document], max_chars: int = 2000) -> str:
        """
        Limit context to maximum characters.
        
        Args:
            docs: List of documents
            max_chars: Maximum characters to include
            
        Returns:
            Limited context string
        """
        context = ""
        for doc in docs:
            if len(context) + len(doc.page_content) <= max_chars:
                context += f"\n{doc.page_content}"
            else:
                break
        return context.strip()
