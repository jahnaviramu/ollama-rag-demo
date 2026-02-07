"""
Test Ollama Integration
Verify that Ollama is running and accessible
"""

from langchain_community.llms import Ollama


def test_ollama_connection():
    """Test basic Ollama connection."""
    print("🔗 Testing Ollama connection...")
    
    try:
        # Initialize with smallest model (tinyllama)
        llm = Ollama(model="tinyllama", temperature=0.7)
        
        # Test prompts
        test_prompts = [
            "What is RAG in one sentence?",
            "Explain embeddings briefly.",
            "What is vector search?",
        ]
        
        print("✅ Connection successful!\n")
        
        for prompt in test_prompts:
            print(f"Prompt: {prompt}")
            response = llm.invoke(prompt)
            print(f"Response: {response}\n")
            print("-" * 60 + "\n")
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\n📝 Make sure Ollama is running:")
        print("   1. Download Ollama from https://ollama.ai")
        print("   2. Run: ollama serve")
        print("   3. Pull tinyllama: ollama pull tinyllama")


if __name__ == "__main__":
    test_ollama_connection()
