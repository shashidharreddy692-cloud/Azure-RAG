@echo off
echo Installing HuggingFace Embeddings...
echo.

call .venv\Scripts\activate

uv pip install langchain-huggingface sentence-transformers

echo.
echo ✅ Installation complete!
echo Now run: python backend.py
pause
