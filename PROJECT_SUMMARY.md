# RAG System Project Summary

## 🎯 Project Overview

This is a complete **Retrieval-Augmented Generation (RAG)** system that allows users to upload PDF documents and ask questions about their content using Azure OpenAI and LangChain.

## 📁 Project Structure

```
RAG-System/
├── backend.py              # FastAPI backend with RAG implementation
├── requirements.txt        # Python dependencies
├── .env                   # Azure OpenAI credentials (DO NOT COMMIT)
├── .gitignore             # Git ignore file
├── README.md              # User documentation
├── PROJECT_SUMMARY.md     # This file
├── test_connection.py     # Azure OpenAI connection test
├── start.bat              # Windows startup script
├── start.sh               # Linux/Mac startup script
├── Shashidhar.pdf         # Sample PDF document
└── static/
    ├── index.html         # Frontend interface
    ├── styles.css         # Styling
    └── script.js          # Frontend logic
```

## 🔑 Key Features

### Backend (FastAPI + LangChain)
- ✅ Azure OpenAI integration with environment variables
- ✅ PDF document processing with PyPDFLoader
- ✅ Text chunking with RecursiveCharacterTextSplitter
- ✅ Vector embeddings with AzureOpenAIEmbeddings
- ✅ In-memory vector store for document retrieval
- ✅ LangChain agent with retrieval tool
- ✅ RESTful API endpoints
- ✅ CORS enabled for frontend communication
- ✅ Health check endpoint

### Frontend (HTML/CSS/JavaScript)
- ✅ Modern, responsive design with gradient background
- ✅ Drag-and-drop PDF upload
- ✅ Real-time chat interface
- ✅ Loading indicators
- ✅ Error handling and status messages
- ✅ Auto-scrolling chat
- ✅ Source citations display

## 🚀 Quick Start

### Option 1: Using Batch Script (Windows)
```bash
start.bat
```

### Option 2: Manual Start
```bash
# Install dependencies
pip install -r requirements.txt

# Test connection
python test_connection.py

# Start server
python backend.py
```

### Option 3: Using Uvicorn
```bash
uvicorn backend:app --reload --host 0.0.0.0 --port 8000
```

Then open: http://localhost:8000

## 🔧 Configuration

All configuration is stored in `.env`:

```env
AZURE_OPENAI_API_KEY="your-api-key"
AZURE_OPENAI_ENDPOINT="https://gettingstarted.openai.azure.com/"
AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4.1-nano"
OPENAI_API_VERSION="2024-12-01-preview"
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Serve frontend HTML |
| POST | `/upload` | Upload and process PDF |
| POST | `/query` | Query the RAG system |
| GET | `/health` | Health check |

## 🔄 Data Flow

1. **Upload Phase:**
   ```
   User uploads PDF → Backend receives file → PyPDFLoader extracts text
   → Text splitter creates chunks → Azure OpenAI creates embeddings
   → Embeddings stored in vector store
   ```

2. **Query Phase:**
   ```
   User asks question → Backend receives query → LangChain agent invokes retrieval tool
   → Vector store finds similar chunks → Azure OpenAI generates answer
   → Answer returned with sources
   ```

## 🛠️ Technologies

### Backend Stack
- **FastAPI**: Modern web framework
- **LangChain**: LLM orchestration and agents
- **Azure OpenAI**: GPT model and embeddings
- **PyPDF**: PDF text extraction
- **python-dotenv**: Environment variable management

### Frontend Stack
- **HTML5**: Structure
- **CSS3**: Styling with modern features (gradients, animations, flexbox, grid)
- **Vanilla JavaScript**: No frameworks, pure JS
- **Fetch API**: HTTP requests

## 🎨 UI Features

- **Gradient Background**: Purple gradient (667eea → 764ba2)
- **Card-based Layout**: Clean, modern cards with shadows
- **Drag & Drop**: Intuitive file upload
- **Responsive Design**: Works on desktop and mobile
- **Smooth Animations**: Fade-in effects for messages
- **Custom Scrollbar**: Styled chat scrollbar
- **Loading States**: Spinner overlay during processing

## 🔒 Security Considerations

1. **API Keys**: Stored in `.env`, not in code
2. **Git Ignore**: `.env` is ignored by git
3. **CORS**: Configured for local development
4. **Input Validation**: File type checking for PDFs
5. **Error Handling**: Graceful error messages

## 📊 Performance

- **Vector Store**: In-memory (fast but not persistent)
- **Chunk Size**: 1000 characters with 200 overlap
- **Retrieval**: Top 3 most similar chunks
- **Streaming**: Not implemented (could be added)

## 🔮 Future Enhancements

Potential improvements:
- [ ] Persistent vector store (Pinecone, Weaviate, etc.)
- [ ] Multiple document support
- [ ] Streaming responses
- [ ] Chat history persistence
- [ ] User authentication
- [ ] Document management (list, delete)
- [ ] Advanced filtering and search
- [ ] Export conversation history
- [ ] Support for other file types (DOCX, TXT)
- [ ] Deployment configuration (Docker, Azure App Service)

## 🐛 Troubleshooting

### Common Issues

1. **"Missing required environment variables"**
   - Solution: Check `.env` file exists and has all variables

2. **"No documents uploaded"**
   - Solution: Upload a PDF before querying

3. **"Error processing PDF"**
   - Solution: Ensure PDF is valid and not password-protected

4. **Connection timeout**
   - Solution: Check Azure OpenAI endpoint and API key

5. **Import errors**
   - Solution: Run `pip install -r requirements.txt`

## 📝 Testing

### Test Azure OpenAI Connection
```bash
python test_connection.py
```

### Test API Endpoints
```bash
# Health check
curl http://localhost:8000/health

# Upload PDF (replace with your file)
curl -X POST -F "file=@Shashidhar.pdf" http://localhost:8000/upload

# Query
curl -X POST -H "Content-Type: application/json" \
  -d '{"query":"What is this document about?"}' \
  http://localhost:8000/query
```

## 📚 Documentation References

- [LangChain Documentation](https://python.langchain.com/)
- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [PyPDF Documentation](https://pypdf.readthedocs.io/)

## 👨‍💻 Development

### Adding New Features

1. **Backend**: Modify `backend.py`
2. **Frontend**: Update files in `static/`
3. **Dependencies**: Add to `requirements.txt`
4. **Configuration**: Add to `.env`

### Code Style
- Python: PEP 8
- JavaScript: ES6+
- CSS: BEM-like naming

## 📄 License

MIT License - Feel free to use and modify!

---

**Created**: April 27, 2026
**Last Updated**: April 27, 2026
**Version**: 1.0.0
