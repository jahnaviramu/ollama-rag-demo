"""
COMMANDS REFERENCE - All commands needed to run the RAG system
Keep this file handy for quick reference
"""

# Save this as a quick reference for all commands you need

COMMANDS = """
==============================================================================
                    COMMANDS REFERENCE
              All commands you need to run your RAG system
==============================================================================


ESSENTIAL COMMANDS
==================

START OLLAMA (REQUIRED - Run in separate terminal):
  ollama serve

TEST CONNECTION (Verify Ollama is working):
  python test_ollama.py

QUICK DEMO (5 minutes):
  python quickstart.py

FULL DEMO (10 minutes - all features):
  python rag_example.py

CUSTOM DATA EXAMPLES (Learn to add your data):
  python custom_documents_example.py

VIEW ALL COMMANDS:
  python COMMANDS_REFERENCE.py


MODEL MANAGEMENT
================

PULL MODELS
  ollama pull tinyllama           # Fastest, smallest (13B)
  ollama pull neural-chat         # Better quality responses
  ollama pull mistral             # Powerful model
  ollama pull llama2              # Full-featured llama

LIST INSTALLED MODELS
  ollama list

RUN MODEL DIRECTLY
  ollama run tinyllama            # Interactive chat
  ollama run neural-chat          # Different model

REMOVE MODEL
  ollama rm tinyllama             # Free up space


DOCUMENTATION COMMANDS
======================

VIEW PROJECT INDEX
  python INDEX.py

VIEW SETUP SUMMARY
  python SETUP_COMPLETE.py

VIEW MODULE GUIDE
  python MODULES_GUIDE.py

VIEW FILE OVERVIEW
  python FILES_OVERVIEW.py

READ DOCUMENTATION
  type README.md                  # Windows
  cat README.md                   # Linux/Mac


PYTHON ENVIRONMENT
==================

ACTIVATE VIRTUAL ENVIRONMENT
  # Windows PowerShell:
  .\\basic-rag-ollama\\venv\\Scripts\\Activate.ps1
  
  # Windows CMD:
  basic-rag-ollama\\venv\\Scripts\\activate.bat
  
  # Linux/Mac:
  source basic-rag-ollama/venv/bin/activate

CHECK PYTHON VERSION
  python --version

CHECK INSTALLED PACKAGES
  pip list

INSTALL MISSING PACKAGES
  pip install langchain ollama chromadb langchain-community sentence-transformers


TESTING & DEBUGGING
===================

TEST OLLAMA CONNECTION
  python test_ollama.py

CHECK IF OLLAMA IS RUNNING
  ollama list

VERIFY PYTHON IMPORTS
  python -c "from vector_store import VectorStoreManager; print('OK')"

TEST EMBEDDINGS
  python -c "from langchain_community.embeddings import HuggingFaceEmbeddings; e = HuggingFaceEmbeddings(); print('OK')"

CHECK VECTOR STORE
  python
  >>> from vector_store import VectorStoreManager
  >>> vs = VectorStoreManager()
  >>> vectorstore = vs.get_vectorstore()
  >>> vectorstore._collection.count()
  >>> exit()


RUNNING YOUR CODE
=================

RUN PYTHON SCRIPT
  python script_name.py

RUN IN PYTHON INTERACTIVE MODE
  python
  >>> from vector_store import VectorStoreManager
  >>> vs = VectorStoreManager()
  >>> exit()

PYTHON SCRIPT WITH ARGUMENTS
  python script_name.py arg1 arg2


COMMON WORKFLOWS
================

COMPLETE SETUP WORKFLOW
  1. ollama serve                 # Terminal 1
  2. python test_ollama.py        # Terminal 2
  3. python quickstart.py
  4. python rag_example.py
  5. python custom_documents_example.py

DEVELOPMENT WORKFLOW
  1. ollama serve                 # Keep running
  2. Edit your Python code
  3. python your_script.py        # Test changes
  4. Repeat steps 2-3

USING YOUR DOCUMENTS
  1. ollama serve
  2. Edit DocumentManager in vector_store.py
  3. python quickstart.py         # Test with your data
  4. Integrate RAGChain into your app


CLEANUP & MAINTENANCE
=====================

CLEAR VECTOR STORE (in Python):
  python
  >>> from vector_store import VectorStoreManager
  >>> vs = VectorStoreManager()
  >>> vs.clear()
  >>> exit()

DELETE CHROMA DATABASE
  rmdir /s chroma_db              # Windows
  rm -rf chroma_db                # Linux/Mac

REMOVE ALL OLLAMA MODELS
  ollama rm tinyllama
  ollama rm neural-chat

CLEAN PYTHON CACHE
  del /s __pycache__              # Windows
  find . -type d -name __pycache__ -exec rm -rf {} +  # Linux/Mac


TROUBLESHOOTING
===============

CHECK OLLAMA STATUS
  ollama list

RESTART OLLAMA
  taskkill /IM ollama.exe /F      # Windows
  pkill ollama                    # Linux/Mac
  ollama serve

TEST PORT 11434
  netstat -an | find "11434"      # Windows
  lsof -i :11434                  # Linux/Mac

VERBOSE ERRORS
  python -v quickstart.py
  python -W all quickstart.py


FILE OPERATIONS
===============

LIST FILES
  dir                 # Windows
  ls                  # Linux/Mac

SHOW FILE CONTENTS
  type file.py        # Windows
  cat file.py         # Linux/Mac

COPY FILE
  copy source.py dest.py          # Windows
  cp source.py dest.py            # Linux/Mac

DELETE FILE
  del file.py         # Windows
  rm file.py          # Linux/Mac


ADVANCED
========

ONE-LINERS
  python test_ollama.py && python quickstart.py
  python --version && ollama list

PROFILE PERFORMANCE
  python -m cProfile -s cumulative script_name.py

RUN WITHOUT CACHE
  python -B quickstart.py


QUICK REFERENCE
===============

Terminal 1 (Keep running):
  ollama serve

Terminal 2 (Run commands):
  python test_ollama.py
  python quickstart.py
  python rag_example.py

Your code template:
  from vector_store import VectorStoreManager, DocumentManager
  from retrievers import DocumentRetriever
  from rag_chain import RAGChain
  
  vs_mgr = VectorStoreManager()
  docs = DocumentManager.create_sample_documents()
  vs_mgr.add_documents(docs)
  
  vectorstore = vs_mgr.get_vectorstore()
  retriever = DocumentRetriever(vectorstore, k=3)
  rag = RAGChain(retriever=retriever)
  
  result = rag.run("Your question here")
  print(result["answer"])


KEYBOARD SHORTCUTS
==================

In Python interactive:
  Ctrl+D   - Exit
  Ctrl+C   - Stop running code
  Up Arrow - Previous command
  Tab      - Auto-complete

In Terminal:
  Ctrl+C   - Stop current process
  Ctrl+L   - Clear screen

==============================================================================
For more details, read README.md or run: python INDEX.py
==============================================================================
"""

if __name__ == "__main__":
    print(COMMANDS)
    
    # Also save to a text file
    with open("COMMANDS.txt", "w", encoding="utf-8") as f:
        f.write(COMMANDS)
    print("\nCommands saved to COMMANDS.txt")
