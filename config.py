"""
Configuration file for RAG Application
"""
import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
VECTOR_DB_DIR = BASE_DIR / "chroma_db"

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
VECTOR_DB_DIR.mkdir(exist_ok=True)

# Embedding model configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384

# LLM Configuration
# Options: "openai", "anthropic", "ollama", "huggingface"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")

# OpenAI Configuration (if using OpenAI)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = "gpt-3.5-turbo"

# Anthropic Configuration (if using Anthropic)
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = "claude-3-sonnet-20240229"

# Ollama Configuration (if using Ollama - local)
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = "llama2-uncensored"  # or "gemma3:1b", "mistral", "codellama", etc.

# HuggingFace Configuration (if using HuggingFace)
HF_MODEL = "microsoft/DialoGPT-medium"

# RAG Configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
TOP_K_RESULTS = 3

# Vector Store Configuration
COLLECTION_NAME = "rag_documents"

