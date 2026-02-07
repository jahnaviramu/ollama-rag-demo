"""
Basic Prompts for RAG System
"""

# System prompts
SYSTEM_PROMPT_RAG = """You are a helpful AI assistant. Use the provided context to answer questions accurately and concisely. 
If the context doesn't contain relevant information, say so explicitly."""

SYSTEM_PROMPT_SUMMARIZE = """Summarize the following text concisely in 2-3 sentences."""

SYSTEM_PROMPT_QA = """Answer the following question based on the provided context. Be specific and cite the context when relevant."""

# Context templates
CONTEXT_TEMPLATE = """Context: {context}

Question: {question}

Answer based only on the context provided above."""

# Question answering templates
QA_TEMPLATE = """Based on the following context, answer the question.

Context: {context}

Question: {question}

Provide a detailed answer:"""

# Few-shot examples for RAG
EXAMPLES = {
    "document_chunking": "Break documents into meaningful chunks of 500-1000 tokens for better retrieval.",
    "context_selection": "Select the top 3-5 most relevant document chunks for answering queries.",
    "answer_generation": "Use retrieved context to generate accurate, grounded responses.",
}

def get_rag_prompt(context: str, question: str) -> str:
    """Generate a RAG prompt with context and question."""
    return CONTEXT_TEMPLATE.format(context=context, question=question)

def get_qa_prompt(context: str, question: str) -> str:
    """Generate a QA prompt."""
    return QA_TEMPLATE.format(context=context, question=question)
