# RAG System with Azure OpenAI and LangChain

A complete Retrieval-Augmented Generation (RAG) system using Azure OpenAI, LangChain, FastAPI backend, and HTML/CSS/JavaScript frontend.

## Features

- 📄 PDF document upload and processing
- 🤖 AI-powered question answering using Azure OpenAI
- 🔍 Semantic search with vector embeddings
- 💬 Interactive chat interface
- 🎨 Modern, responsive UI

## Prerequisites

- Python 3.8 or higher
- Azure OpenAI API access with a deployed model
- pip (Python package manager)

## Installation

1. **Create a virtual environment (if not already created):**

```bash
uv venv
```

2. **Activate the virtual environment:**

```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

3. **Install Python dependencies:**

```bash
uv pip install -r requirements.txt
```

4. **Environment Variables:**

The `.env` file is already configured with your Azure OpenAI credentials:
- `AZURE_OPENAI_API_KEY`: Your Azure OpenAI API key
- `AZURE_OPENAI_ENDPOINT`: Your Azure OpenAI endpoint
- `AZURE_OPENAI_DEPLOYMENT_NAME`: Your deployment name (gpt-4.1-nano)
- `OPENAI_API_VERSION`: API version

## Running the Application

1. **Start the FastAPI backend:**

```bash
python backend.py
```

Or using uvicorn directly:

```bash
uvicorn backend:app --reload --host 0.0.0.0 --port 8000
```

2. **Open your browser:**

Navigate to: `http://localhost:8000`

## Usage

1. **Upload a PDF:**
   - Click the upload area or drag and drop a PDF file
   - Wait for the processing to complete

2. **Ask Questions:**
   - Type your question in the input box
   - Press Enter or click Send
   - The AI will retrieve relevant information from the PDF and answer your question

## Project Structure

```
.
├── backend.py              # FastAPI backend with RAG logic
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables (Azure OpenAI credentials)
├── README.md              # This file
├── Shashidhar.pdf         # Sample PDF document
└── static/
    ├── index.html         # Frontend HTML
    ├── styles.css         # CSS styling
    └── script.js          # JavaScript logic
```

## API Endpoints

### `GET /`
Serves the frontend HTML page

### `POST /upload`
Upload and process a PDF file
- **Request:** multipart/form-data with PDF file
- **Response:** Upload status with document statistics

### `POST /query`
Query the RAG system
- **Request:** JSON with `query` field
- **Response:** JSON with `answer` and `sources` fields

### `GET /health`
Health check endpoint
- **Response:** System status and initialization state

## How It Works

1. **Document Processing:**
   - PDF is uploaded and loaded using PyPDFLoader
   - Text is split into chunks using RecursiveCharacterTextSplitter
   - Chunks are embedded using Azure OpenAI embeddings
   - Embeddings are stored in an in-memory vector store

2. **Question Answering:**
   - User query is sent to the backend
   - LangChain agent uses a retrieval tool to find relevant chunks
   - Azure OpenAI generates an answer based on retrieved context
   - Answer is returned with source citations

## Technologies Used

- **Backend:**
  - FastAPI - Web framework
  - LangChain - LLM orchestration
  - Azure OpenAI - Language model and embeddings
  - PyPDF - PDF processing

- **Frontend:**
  - HTML5
  - CSS3 (with modern gradients and animations)
  - Vanilla JavaScript (no frameworks)

## Troubleshooting

### "Missing required environment variables"
- Check that your `.env` file exists and contains all required variables

### "No documents uploaded"
- Make sure to upload a PDF before asking questions

### "Error processing PDF"
- Ensure the PDF is not corrupted or password-protected
- Check that the file is a valid PDF

## Security Notes

- The `.env` file contains sensitive API keys
- Add `.env` to `.gitignore` before committing to version control
- Never share your API keys publicly

## License

MIT License
