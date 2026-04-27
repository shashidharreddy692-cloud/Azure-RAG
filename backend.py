import os
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
import tempfile
import shutil
import json

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="RAG System with Azure OpenAI")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables
vector_store = None
embeddings = None
model = None

# Request/Response models
class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str
    sources: list = []

# Initialize Azure OpenAI components
def initialize_azure_openai():
    global embeddings, model
    
    api_key = os.getenv("AZURE_OPENAI_API_KEY")
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
    api_version = os.getenv("OPENAI_API_VERSION")
    use_local_embeddings = os.getenv("USE_LOCAL_EMBEDDINGS", "true").lower() == "true"
    
    if not all([api_key, endpoint, deployment, api_version]):
        raise ValueError("Missing required environment variables")
    
    # Initialize embeddings
    if use_local_embeddings:
        print("📦 Using local HuggingFace embeddings (no Azure embeddings deployment needed)")
        from langchain_huggingface import HuggingFaceEmbeddings
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2"
        )
    else:
        print("☁️ Using Azure OpenAI embeddings")
        embeddings = AzureOpenAIEmbeddings(
            azure_endpoint=endpoint,
            azure_deployment=deployment,
            openai_api_key=api_key,
            openai_api_version=api_version,
        )
    
    # Initialize chat model (always Azure)
    print(f"☁️ Using Azure OpenAI chat model: {deployment}")
    model = AzureChatOpenAI(
        azure_endpoint=endpoint,
        azure_deployment=deployment,
        openai_api_key=api_key,
        openai_api_version=api_version,
        temperature=0.7,
        max_tokens=1000,
    )
    
    return embeddings, model

# Initialize vector store
def initialize_vector_store():
    global vector_store, embeddings
    if embeddings is None:
        initialize_azure_openai()
    vector_store = InMemoryVectorStore(embeddings)
    return vector_store

# Create retrieval tool
@tool
def retrieve_context(query: str) -> str:
    """Retrieve information from the uploaded PDF document to help answer a query.
    
    Args:
        query: The search query to find relevant information in the document
        
    Returns:
        A string containing relevant context from the document with page numbers
    """
    if vector_store is None:
        return "No documents have been uploaded yet."
    
    try:
        retrieved_docs = vector_store.similarity_search(query, k=3)
        
        if not retrieved_docs:
            return "No relevant information found in the document."
        
        context_parts = []
        for i, doc in enumerate(retrieved_docs, 1):
            page = doc.metadata.get('page', 'unknown')
            content = doc.page_content[:500]  # Limit content length
            context_parts.append(f"[Source {i} - Page {page}]\n{content}")
        
        return "\n\n".join(context_parts)
    except Exception as e:
        return f"Error retrieving context: {str(e)}"

# Function to use tools with the model
def query_with_tools(user_query: str) -> dict:
    """Query the RAG system using tools"""
    global model
    
    if model is None:
        raise ValueError("Model not initialized")
    
    # Bind the tool to the model
    tools = [retrieve_context]
    model_with_tools = model.bind_tools(tools)
    
    # System message
    system_msg = SystemMessage(content="""You are a helpful AI assistant with access to a document retrieval tool.

When answering questions:
1. ALWAYS use the retrieve_context tool first to search for relevant information
2. Base your answers strictly on the retrieved context
3. If the context doesn't contain relevant information, say you don't know
4. Cite the page numbers when providing information
5. Be concise and accurate

Do not make up information that isn't in the retrieved context.""")
    
    # User message
    user_msg = HumanMessage(content=user_query)
    
    # First call - model decides to use tool
    messages = [system_msg, user_msg]
    response = model_with_tools.invoke(messages)
    
    # Check if model wants to use tools
    if response.tool_calls:
        # Execute tool calls
        messages.append(response)
        
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            
            # Execute the tool
            if tool_name == "retrieve_context":
                tool_result = retrieve_context.invoke(tool_args)
                
                # Add tool result to messages
                from langchain_core.messages import ToolMessage
                messages.append(
                    ToolMessage(
                        content=tool_result,
                        tool_call_id=tool_call["id"]
                    )
                )
        
        # Second call - model generates final answer with context
        final_response = model_with_tools.invoke(messages)
        
        return {
            "answer": final_response.content,
            "tool_used": True,
            "context": tool_result if 'tool_result' in locals() else None
        }
    else:
        # Model answered without using tools
        return {
            "answer": response.content,
            "tool_used": False,
            "context": None
        }

# Startup event
@app.on_event("startup")
async def startup_event():
    try:
        initialize_azure_openai()
        initialize_vector_store()
        print("✅ Azure OpenAI and RAG system initialized successfully")
        
        # Load static PDF automatically
        pdf_path = "Shashidhar.pdf"
        if os.path.exists(pdf_path):
            print(f"📄 Loading static PDF: {pdf_path}")
            loader = PyPDFLoader(pdf_path)
            docs = loader.load()
            
            # Split documents
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                add_start_index=True,
            )
            all_splits = text_splitter.split_documents(docs)
            
            # Add to vector store
            document_ids = vector_store.add_documents(documents=all_splits)
            
            print(f"✅ Loaded {len(docs)} pages, created {len(all_splits)} chunks")
        else:
            print(f"⚠️ Static PDF not found: {pdf_path}")
            
    except Exception as e:
        print(f"❌ Error during initialization: {str(e)}")
        raise

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Routes
@app.get("/")
async def read_root():
    return FileResponse("static/index.html")

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """Upload and process a PDF file"""
    global vector_store
    
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    try:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            shutil.copyfileobj(file.file, tmp_file)
            tmp_path = tmp_file.name
        
        # Load PDF
        loader = PyPDFLoader(tmp_path)
        docs = loader.load()
        
        # Split documents
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            add_start_index=True,
        )
        all_splits = text_splitter.split_documents(docs)
        
        # Add to vector store
        if vector_store is None:
            initialize_vector_store()
        
        document_ids = vector_store.add_documents(documents=all_splits)
        
        # Clean up temp file
        os.unlink(tmp_path)
        
        return {
            "message": "PDF uploaded and processed successfully",
            "filename": file.filename,
            "chunks": len(all_splits),
            "pages": len(docs)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")

@app.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    """Query the RAG system"""
    
    if model is None:
        raise HTTPException(status_code=400, detail="System not initialized. Please upload a PDF first.")
    
    if vector_store is None or len(vector_store.store) == 0:
        raise HTTPException(status_code=400, detail="No documents uploaded. Please upload a PDF first.")
    
    try:
        # Query using tools
        result = query_with_tools(request.query)
        
        # Extract sources from context if available
        sources = []
        if result.get("context"):
            # Simple extraction of page numbers from context
            import re
            pages = re.findall(r'Page (\d+)', result["context"])
            sources = [{"page": page} for page in set(pages)]
        
        return QueryResponse(
            answer=result["answer"],
            sources=sources
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "vector_store_initialized": vector_store is not None,
        "model_initialized": model is not None,
        "documents_loaded": vector_store is not None and len(vector_store.store) > 0
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
