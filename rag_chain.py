"""
Basic RAG Chain Implementation
Combines retrieval and generation for question answering
"""

from typing import List, Tuple
from langchain_community.llms import Ollama
from langchain_core.documents import Document
from retrievers import DocumentRetriever, ContextCompressor
from basic_prompts import get_rag_prompt


class RAGChain:
    """Complete RAG chain for question answering."""
    
    def __init__(
        self,
        retriever: DocumentRetriever,
        llm: Ollama = None,
        model_name: str = "tinyllama"
    ):
        """
        Initialize RAG chain.
        
        Args:
            retriever: DocumentRetriever instance
            llm: Ollama LLM instance (optional, will create if not provided)
            model_name: Name of Ollama model to use
        """
        self.retriever = retriever
        self.llm = llm or Ollama(model=model_name)
        self.context_compressor = ContextCompressor()
    
    def retrieve(self, query: str) -> List[Document]:
        """
        Retrieve relevant documents for query.
        
        Args:
            query: Query string
            
        Returns:
            List of relevant documents
        """
        docs = self.retriever.retrieve(query)
        return docs
    
    def retrieve_with_scores(self, query: str) -> List[Tuple[Document, float]]:
        """
        Retrieve documents with relevance scores.
        
        Args:
            query: Query string
            
        Returns:
            List of (document, score) tuples
        """
        return self.retriever.retrieve_with_scores(query)
    
    def format_context(self, docs: List[Document]) -> str:
        """
        Format retrieved documents into context.
        
        Args:
            docs: List of documents
            
        Returns:
            Formatted context string
        """
        return self.context_compressor.format_docs(docs)
    
    def generate_answer(self, context: str, query: str) -> str:
        """
        Generate answer using LLM with context.
        
        Args:
            context: Retrieved context
            query: User query
            
        Returns:
            Generated answer
        """
        prompt = get_rag_prompt(context, query)
        answer = self.llm.invoke(prompt)
        return answer
    
    def run(self, query: str, verbose: bool = False) -> dict:
        """
        Run complete RAG chain.
        
        Args:
            query: User query
            verbose: Print intermediate steps
            
        Returns:
            Dictionary with query, context, and answer
        """
        if verbose:
            print(f"\n🔍 Query: {query}\n")
        
        # Retrieve
        docs = self.retrieve(query)
        if verbose:
            print(f"📚 Retrieved {len(docs)} documents\n")
        
        # Format context
        context = self.format_context(docs)
        if verbose:
            print(f"📝 Context:\n{context[:500]}...\n" if len(context) > 500 else f"📝 Context:\n{context}\n")
        
        # Generate answer
        answer = self.generate_answer(context, query)
        if verbose:
            print(f"💡 Answer:\n{answer}\n")
        
        return {
            "query": query,
            "context": context,
            "answer": answer,
            "documents": docs
        }
    
    def run_batch(self, queries: List[str], verbose: bool = False) -> List[dict]:
        """
        Run RAG chain on multiple queries.
        
        Args:
            queries: List of queries
            verbose: Print intermediate steps
            
        Returns:
            List of results
        """
        results = []
        for query in queries:
            result = self.run(query, verbose=verbose)
            results.append(result)
        return results


class RAGBuilder:
    """Builder for easy RAG chain setup."""
    
    def __init__(self, retriever: DocumentRetriever):
        """
        Initialize builder.
        
        Args:
            retriever: DocumentRetriever instance
        """
        self.retriever = retriever
        self.llm = None
        self.model_name = "tinyllama"
    
    def with_model(self, model_name: str) -> "RAGBuilder":
        """
        Set Ollama model.
        
        Args:
            model_name: Model name (e.g., 'tinyllama', 'neural-chat')
            
        Returns:
            Builder instance for chaining
        """
        self.model_name = model_name
        return self
    
    def with_llm(self, llm: Ollama) -> "RAGBuilder":
        """
        Set custom LLM instance.
        
        Args:
            llm: Ollama LLM instance
            
        Returns:
            Builder instance for chaining
        """
        self.llm = llm
        return self
    
    def build(self) -> RAGChain:
        """
        Build RAG chain.
        
        Returns:
            RAGChain instance
        """
        return RAGChain(
            retriever=self.retriever,
            llm=self.llm,
            model_name=self.model_name
        )
