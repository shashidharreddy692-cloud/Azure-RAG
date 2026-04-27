# System Architecture

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACE                          │
│                     (HTML/CSS/JavaScript)                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │ Upload Area  │  │ Chat Display │  │ Input Field  │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST API
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FASTAPI BACKEND                            │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    API Endpoints                          │  │
│  │  • POST /upload  • POST /query  • GET /health            │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                  LangChain Agent                          │  │
│  │  ┌────────────────┐  ┌────────────────┐                 │  │
│  │  │ Retrieval Tool │  │  Agent Prompt  │                 │  │
│  │  └────────────────┘  └────────────────┘                 │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              Document Processing Pipeline                 │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐               │  │
│  │  │ PyPDF    │→ │ Splitter │→ │ Embedder │               │  │
│  │  │ Loader   │  │          │  │          │               │  │
│  │  └──────────┘  └──────────┘  └──────────┘               │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              In-Memory Vector Store                       │  │
│  │  • Document chunks                                        │  │
│  │  • Vector embeddings                                      │  │
│  │  • Metadata (page numbers, etc.)                         │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              │ Azure OpenAI API
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      AZURE OPENAI                               │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              GPT-4.1-nano Deployment                      │  │
│  │  • Text generation                                        │  │
│  │  • Embeddings generation                                  │  │
│  │  • Context understanding                                  │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow Diagrams

### Upload Flow

```
┌──────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│ User │────▶│ Frontend │────▶│ Backend  │────▶│ PyPDF    │
└──────┘     └──────────┘     └──────────┘     └──────────┘
                                     │               │
                                     │               ▼
                                     │          ┌──────────┐
                                     │          │ Extract  │
                                     │          │ Text     │
                                     │          └──────────┘
                                     │               │
                                     │               ▼
                                     │          ┌──────────┐
                                     │          │ Split    │
                                     │          │ Chunks   │
                                     │          └──────────┘
                                     │               │
                                     │               ▼
                                     │          ┌──────────┐
                                     │◀─────────│ Azure    │
                                     │          │ Embed    │
                                     │          └──────────┘
                                     ▼
                                ┌──────────┐
                                │ Vector   │
                                │ Store    │
                                └──────────┘
```

### Query Flow

```
┌──────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│ User │────▶│ Frontend │────▶│ Backend  │────▶│ LangChain│
│Query │     │          │     │          │     │ Agent    │
└──────┘     └──────────┘     └──────────┘     └──────────┘
                                                      │
                                                      ▼
                                                 ┌──────────┐
                                                 │Retrieval │
                                                 │ Tool     │
                                                 └──────────┘
                                                      │
                                                      ▼
                                                 ┌──────────┐
                                                 │ Vector   │
                                                 │ Search   │
                                                 └──────────┘
                                                      │
                                                      ▼
                                                 ┌──────────┐
                                                 │ Top K    │
                                                 │ Chunks   │
                                                 └──────────┘
                                                      │
                                                      ▼
                                                 ┌──────────┐
                                                 │ Azure    │
                                                 │ OpenAI   │
                                                 │ Generate │
                                                 └──────────┘
                                                      │
                                                      ▼
┌──────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
│ User │◀────│ Frontend │◀────│ Backend  │◀────│ Answer + │
│      │     │          │     │          │     │ Sources  │
└──────┘     └──────────┘     └──────────┘     └──────────┘
```

## 🧩 Component Details

### Frontend Components

```
static/
├── index.html
│   ├── Upload Section
│   │   ├── Drag & Drop Area
│   │   └── Status Messages
│   └── Chat Section
│       ├── Message Display
│       └── Input Area
│
├── styles.css
│   ├── Layout (Grid/Flexbox)
│   ├── Components (Cards, Buttons)
│   ├── Animations
│   └── Responsive Design
│
└── script.js
    ├── File Upload Handler
    ├── API Communication
    ├── Message Rendering
    └── Event Listeners
```

### Backend Components

```
backend.py
├── FastAPI Application
│   ├── CORS Middleware
│   └── Static File Serving
│
├── Azure OpenAI Integration
│   ├── AzureChatOpenAI
│   └── AzureOpenAIEmbeddings
│
├── Document Processing
│   ├── PyPDFLoader
│   ├── RecursiveCharacterTextSplitter
│   └── InMemoryVectorStore
│
├── LangChain Agent
│   ├── Retrieval Tool
│   ├── Agent Prompt
│   └── AgentExecutor
│
└── API Endpoints
    ├── POST /upload
    ├── POST /query
    └── GET /health
```

## 🔐 Security Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Security Layers                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  1. Environment Variables (.env)                        │
│     • API keys not in code                             │
│     • Loaded at runtime                                │
│                                                         │
│  2. Git Ignore                                          │
│     • .env excluded from version control               │
│     • Prevents accidental commits                      │
│                                                         │
│  3. CORS Configuration                                  │
│     • Controlled origin access                         │
│     • Development: allow all                           │
│     • Production: specific domains                     │
│                                                         │
│  4. Input Validation                                    │
│     • File type checking (PDF only)                    │
│     • Request validation (Pydantic)                    │
│                                                         │
│  5. Error Handling                                      │
│     • No sensitive data in errors                      │
│     • Graceful failure messages                        │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## 📊 Data Models

### Request Models

```python
class QueryRequest(BaseModel):
    query: str  # User's question

class UploadFile:
    filename: str
    content_type: str
    file: BinaryIO
```

### Response Models

```python
class QueryResponse(BaseModel):
    answer: str          # AI-generated answer
    sources: list        # Source documents with metadata

class UploadResponse:
    message: str         # Status message
    filename: str        # Uploaded filename
    chunks: int          # Number of chunks created
    pages: int           # Number of pages in PDF

class HealthResponse:
    status: str                      # "healthy"
    vector_store_initialized: bool
    agent_initialized: bool
    documents_loaded: bool
```

### Document Structure

```python
Document:
    page_content: str    # Text content
    metadata: dict
        - page: int      # Page number
        - source: str    # File path
        - total_pages: int
        - producer: str
        - creator: str
        # ... other PDF metadata
```

## 🔧 Configuration Flow

```
.env file
    │
    ├─▶ AZURE_OPENAI_API_KEY ────────┐
    ├─▶ AZURE_OPENAI_ENDPOINT ───────┤
    ├─▶ AZURE_OPENAI_DEPLOYMENT_NAME ┼─▶ load_dotenv()
    └─▶ OPENAI_API_VERSION ──────────┘
                                      │
                                      ▼
                              os.getenv("KEY")
                                      │
                                      ▼
                          ┌───────────────────────┐
                          │ Azure OpenAI Client   │
                          │ • Chat Model          │
                          │ • Embeddings Model    │
                          └───────────────────────┘
```

## 🚀 Deployment Architecture

### Local Development

```
┌──────────────────────────────────────┐
│         Local Machine                │
│  ┌────────────────────────────────┐  │
│  │  Python Process                │  │
│  │  • FastAPI (port 8000)         │  │
│  │  • Uvicorn ASGI Server         │  │
│  └────────────────────────────────┘  │
│                │                      │
│                ▼                      │
│  ┌────────────────────────────────┐  │
│  │  Browser                       │  │
│  │  • http://localhost:8000       │  │
│  └────────────────────────────────┘  │
└──────────────────────────────────────┘
                │
                ▼
        Azure OpenAI API
```

### Production (Potential)

```
┌─────────────────────────────────────────────┐
│              Azure Cloud                    │
│  ┌───────────────────────────────────────┐  │
│  │  Azure App Service / Container        │  │
│  │  • FastAPI Application                │  │
│  │  • Gunicorn/Uvicorn                   │  │
│  └───────────────────────────────────────┘  │
│                │                             │
│                ▼                             │
│  ┌───────────────────────────────────────┐  │
│  │  Azure Blob Storage (Optional)        │  │
│  │  • PDF Storage                        │  │
│  └───────────────────────────────────────┘  │
│                │                             │
│                ▼                             │
│  ┌───────────────────────────────────────┐  │
│  │  Azure OpenAI Service                 │  │
│  │  • GPT-4.1-nano                       │  │
│  │  • Embeddings                         │  │
│  └───────────────────────────────────────┘  │
└─────────────────────────────────────────────┘
                │
                ▼
        ┌───────────────┐
        │  End Users    │
        │  (Browsers)   │
        └───────────────┘
```

## 📈 Scalability Considerations

### Current Limitations
- In-memory vector store (not persistent)
- Single-instance deployment
- No caching layer
- Synchronous processing

### Scaling Options

```
┌─────────────────────────────────────────────────────────┐
│                  Scaling Strategy                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  1. Vector Store                                        │
│     • Replace InMemoryVectorStore with:                │
│       - Pinecone                                       │
│       - Weaviate                                       │
│       - Azure Cognitive Search                         │
│       - FAISS with persistence                         │
│                                                         │
│  2. Caching                                             │
│     • Redis for query results                          │
│     • CDN for static files                             │
│                                                         │
│  3. Load Balancing                                      │
│     • Multiple backend instances                       │
│     • Azure Load Balancer                              │
│                                                         │
│  4. Async Processing                                    │
│     • Background tasks for uploads                     │
│     • Celery/RQ for job queue                          │
│                                                         │
│  5. Database                                            │
│     • PostgreSQL for metadata                          │
│     • Document management                              │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## 🔍 Monitoring & Observability

```
┌─────────────────────────────────────────────────────────┐
│              Monitoring Points                          │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  • API Response Times                                   │
│  • Azure OpenAI API Latency                            │
│  • Document Processing Time                             │
│  • Vector Search Performance                            │
│  • Error Rates                                          │
│  • Token Usage (costs)                                  │
│  • User Query Patterns                                  │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

**Architecture Version**: 1.0.0  
**Last Updated**: April 27, 2026
