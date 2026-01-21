#!/bin/bash

# Setup script for RAG Application

echo "🚀 Setting up RAG Application..."

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env file with your API keys if needed"
fi

# Create data directory if it doesn't exist
mkdir -p data
mkdir -p chroma_db

echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo "  Web UI: streamlit run app.py"
echo "  CLI: python main.py --interactive"
echo ""
echo "Don't forget to:"
echo "  1. Add documents to the data/ directory"
echo "  2. Set up your LLM provider (Ollama recommended for local testing)"
echo "  3. Run ingestion: python main.py --ingest"

