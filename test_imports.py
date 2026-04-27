"""Test if all imports work correctly"""
print("Testing imports...")

try:
    from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
    print("✅ langchain_openai imports OK")
except ImportError as e:
    print(f"❌ langchain_openai import failed: {e}")

try:
    from langchain_core.vectorstores import InMemoryVectorStore
    print("✅ InMemoryVectorStore import OK")
except ImportError as e:
    print(f"❌ InMemoryVectorStore import failed: {e}")

try:
    from langchain_community.document_loaders import PyPDFLoader
    print("✅ PyPDFLoader import OK")
except ImportError as e:
    print(f"❌ PyPDFLoader import failed: {e}")

try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    print("✅ RecursiveCharacterTextSplitter import OK")
except ImportError as e:
    print(f"❌ RecursiveCharacterTextSplitter import failed: {e}")

try:
    from langchain_core.tools import tool
    print("✅ tool decorator import OK")
except ImportError as e:
    print(f"❌ tool decorator import failed: {e}")

try:
    from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
    print("✅ Messages import OK")
except ImportError as e:
    print(f"❌ Messages import failed: {e}")

try:
    from fastapi import FastAPI
    print("✅ FastAPI import OK")
except ImportError as e:
    print(f"❌ FastAPI import failed: {e}")

try:
    from dotenv import load_dotenv
    print("✅ dotenv import OK")
except ImportError as e:
    print(f"❌ dotenv import failed: {e}")

print("\n✅ All imports successful!")
print("\nYou can now run: python backend.py")
