# Quick Start Guide

## Step-by-Step Instructions

### 1. Setup Virtual Environment

```bash
# Create virtual environment
uv venv

# Activate it
.venv\Scripts\activate
```

### 2. Install Dependencies

```bash
# Install all required packages
uv pip install -r requirements.txt
```

### 3. Verify Installation

```bash
# Test if all imports work
python test_imports.py
```

You should see:
```
✅ langchain_openai imports OK
✅ InMemoryVectorStore import OK
✅ PyPDFLoader import OK
✅ RecursiveCharacterTextSplitter import OK
✅ tool decorator import OK
✅ Messages import OK
✅ FastAPI import OK
✅ dotenv import OK

✅ All imports successful!
```

### 4. Test Azure OpenAI Connection

```bash
python test_connection.py
```

You should see a successful response from Azure OpenAI.

### 5. Start the Backend Server

```bash
python backend.py
```

You should see:
```
✅ Azure OpenAI and RAG system initialized successfully
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 6. Open the Application

Open your browser and navigate to:
```
http://localhost:8000
```

## Using the Application

### Upload a PDF

1. Click the upload area or drag and drop a PDF file
2. Wait for processing to complete
3. You'll see a success message with the number of pages and chunks

### Ask Questions

1. Type your question in the input box
2. Press Enter or click Send
3. The AI will:
   - Use the `retrieve_context` tool to search the document
   - Find relevant information
   - Generate an answer based on the context
   - Cite page numbers

## Example Questions

After uploading `Shashidhar.pdf`, try asking:

- "What is this document about?"
- "Summarize the main points"
- "What information is on page 3?"
- "Tell me about [specific topic in your PDF]"

## Troubleshooting

### Import Errors

If you see import errors:
```bash
# Make sure virtual environment is activated
.venv\Scripts\activate

# Reinstall dependencies
uv pip install -r requirements.txt
```

### "No module named 'langchain_openai'"

Make sure you're running Python from the virtual environment:
```bash
# Windows
.venv\Scripts\python.exe backend.py

# Not just
python backend.py
```

### Azure OpenAI Connection Errors

Check your `.env` file has the correct values:
```env
AZURE_OPENAI_API_KEY="your-key-here"
AZURE_OPENAI_ENDPOINT="https://your-endpoint.openai.azure.com/"
AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4.1-nano"
OPENAI_API_VERSION="2024-12-01-preview"
```

### Port Already in Use

If port 8000 is already in use:
```bash
# Use a different port
uvicorn backend:app --port 8001
```

Then open: http://localhost:8001

## Architecture

The system uses:

1. **Tool-Based RAG**: The AI model has access to a `retrieve_context` tool
2. **Two-Step Process**:
   - Step 1: Model calls `retrieve_context` tool with a search query
   - Step 2: Model generates answer using the retrieved context
3. **Vector Search**: Documents are embedded and stored in an in-memory vector store
4. **Semantic Search**: User queries are matched against document embeddings

## API Endpoints

### GET /
Serves the frontend HTML

### POST /upload
Upload a PDF file
- **Request**: multipart/form-data with PDF file
- **Response**: 
  ```json
  {
    "message": "PDF uploaded and processed successfully",
    "filename": "document.pdf",
    "chunks": 42,
    "pages": 10
  }
  ```

### POST /query
Query the RAG system
- **Request**: 
  ```json
  {
    "query": "What is this document about?"
  }
  ```
- **Response**: 
  ```json
  {
    "answer": "This document is about...",
    "sources": [{"page": "1"}, {"page": "3"}]
  }
  ```

### GET /health
Health check
- **Response**: 
  ```json
  {
    "status": "healthy",
    "vector_store_initialized": true,
    "model_initialized": true,
    "documents_loaded": true
  }
  ```

## Next Steps

- Upload your own PDF documents
- Experiment with different questions
- Check the browser console for debugging
- Monitor the backend logs for tool usage

## Support

If you encounter issues:
1. Check the backend logs in the terminal
2. Check the browser console (F12)
3. Verify your Azure OpenAI credentials
4. Make sure the PDF is not password-protected
