# Embeddings Solution

## Problem

The error you encountered:
```
Error code: 400 - The embeddings operation does not work with the specified model, gpt-4.1-nano
```

This happens because:
- `gpt-4.1-nano` is a **chat completion model** (for generating text)
- **Embeddings models** are different (for converting text to vectors)
- Azure OpenAI requires separate deployments for each

## Solution: Use Local Embeddings

Instead of requiring you to create another Azure deployment, we're using **local HuggingFace embeddings**:

✅ **Advantages:**
- No additional Azure deployment needed
- Free to use
- Works offline
- Fast and efficient
- Good quality embeddings

❌ **Disadvantages:**
- First run downloads the model (~80MB)
- Slightly slower than Azure embeddings

## How It Works

### Architecture

```
┌─────────────────────────────────────────┐
│         Your Application                │
├─────────────────────────────────────────┤
│                                         │
│  Chat Model (Azure OpenAI)              │
│  └─ gpt-4.1-nano                       │
│     └─ Generates answers               │
│                                         │
│  Embeddings (Local HuggingFace)        │
│  └─ sentence-transformers/all-MiniLM   │
│     └─ Converts text to vectors        │
│                                         │
└─────────────────────────────────────────┘
```

### Configuration

The `.env` file now includes:
```env
USE_LOCAL_EMBEDDINGS="true"
```

This tells the system to use local embeddings instead of Azure.

## Installation Steps

### Option 1: Quick Install (Recommended)

```bash
# Activate virtual environment
.venv\Scripts\activate

# Run the installation script
install_embeddings.bat
```

### Option 2: Manual Install

```bash
# Activate virtual environment
.venv\Scripts\activate

# Install the packages
uv pip install langchain-huggingface sentence-transformers
```

### Option 3: Full Reinstall

```bash
# Activate virtual environment
.venv\Scripts\activate

# Install all dependencies
uv pip install -r requirements.txt
```

## First Run

When you first start the backend, it will:

1. Download the embeddings model (~80MB)
2. Cache it locally
3. Use it for all future runs

You'll see:
```
📦 Using local HuggingFace embeddings (no Azure embeddings deployment needed)
Downloading model...
✅ Azure OpenAI and RAG system initialized successfully
```

## Alternative: Use Azure Embeddings

If you prefer to use Azure embeddings instead:

### Step 1: Create Embeddings Deployment in Azure

1. Go to Azure OpenAI Studio
2. Create a new deployment
3. Choose an embeddings model (e.g., `text-embedding-ada-002`)
4. Note the deployment name

### Step 2: Update .env

```env
AZURE_OPENAI_API_KEY="your-key"
AZURE_OPENAI_ENDPOINT="https://your-endpoint.openai.azure.com/"
AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4.1-nano"
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="text-embedding-ada-002"  # Add this
OPENAI_API_VERSION="2024-12-01-preview"
USE_LOCAL_EMBEDDINGS="false"  # Change to false
```

### Step 3: Update backend.py

You would need to modify the embeddings initialization to use the separate deployment name.

## Embeddings Model Details

### Local Model: sentence-transformers/all-MiniLM-L6-v2

- **Size**: ~80MB
- **Dimensions**: 384
- **Speed**: ~1000 sentences/second on CPU
- **Quality**: Good for general purpose
- **Language**: English (primarily)

### Performance

For a typical PDF:
- **10 pages** → ~30 chunks → ~2 seconds to embed
- **50 pages** → ~150 chunks → ~8 seconds to embed
- **100 pages** → ~300 chunks → ~15 seconds to embed

## Troubleshooting

### "No module named 'sentence_transformers'"

```bash
.venv\Scripts\activate
uv pip install sentence-transformers
```

### "No module named 'langchain_huggingface'"

```bash
.venv\Scripts\activate
uv pip install langchain-huggingface
```

### Model Download Fails

If the model download fails:
1. Check your internet connection
2. Try again (it will resume)
3. Or manually download from: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

### Still Want Azure Embeddings?

Set in `.env`:
```env
USE_LOCAL_EMBEDDINGS="false"
```

Then create an embeddings deployment in Azure OpenAI Studio.

## Testing

After installation, test the system:

```bash
# Start backend
python backend.py

# You should see:
# 📦 Using local HuggingFace embeddings
# ☁️ Using Azure OpenAI chat model: gpt-4.1-nano
# ✅ Azure OpenAI and RAG system initialized successfully
```

Then:
1. Open http://localhost:8000
2. Upload a PDF
3. Ask questions

## Summary

✅ **Current Setup:**
- Chat: Azure OpenAI (gpt-4.1-nano)
- Embeddings: Local HuggingFace (free)
- Works out of the box
- No additional Azure configuration needed

This is the recommended setup for development and testing!
