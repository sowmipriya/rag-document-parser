# 🤖 RAG Application

A complete, end-to-end Retrieval-Augmented Generation (RAG) application built with LangChain, ChromaDB, and Streamlit. This application demonstrates how to build a production-ready RAG system that can answer questions based on your own documents.

## ✨ Features

- 📚 **Document Ingestion**: Process and chunk documents (TXT, PDF)
- 🔍 **Semantic Search**: Find relevant documents using vector similarity
- 💬 **Question Answering**: Get AI-powered answers with source citations
- 🎨 **Web Interface**: Beautiful Streamlit UI for easy interaction
- 🖥️ **CLI Support**: Command-line interface for automation
- 🔌 **Multiple LLM Providers**: Support for Ollama (local), OpenAI, and Anthropic

## 🏗️ Architecture

```
┌─────────────┐
│  Documents  │
└──────┬──────┘
       │
       ▼
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Loader    │────▶│   Chunker    │────▶│  Embeddings │
└─────────────┘     └──────────────┘     └──────┬──────┘
                                                 │
                                                 ▼
                                          ┌─────────────┐
                                          │Vector Store │
                                          │  (ChromaDB) │
                                          └──────┬──────┘
                                                 │
       ┌─────────────────────────────────────────┘
       │
       ▼
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   Query     │────▶│  Retrieval   │────▶│    LLM      │
└─────────────┘     └──────────────┘     └─────────────┘
                                                 │
                                                 ▼
                                          ┌─────────────┐
                                          │   Answer    │
                                          └─────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip or conda

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd rag_project
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up LLM Provider** (choose one)

   **Option A: Ollama (Local, Recommended for testing)**
   ```bash
   # Install Ollama from https://ollama.ai
   ollama pull llama2  # or mistral, codellama, etc.
   ```
   Update `config.py` or set environment variable:
   ```bash
   export LLM_PROVIDER=ollama
   ```

   **Option B: OpenAI**
   ```bash
   export OPENAI_API_KEY=your_api_key_here
   export LLM_PROVIDER=openai
   ```

   **Option C: Anthropic**
   ```bash
   export ANTHROPIC_API_KEY=your_api_key_here
   export LLM_PROVIDER=anthropic
   ```

### Running the Application

#### Web Interface (Recommended)

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

#### Command Line Interface

**Ingest documents:**
```bash
python main.py --ingest
```

**Query the system:**
```bash
python main.py --query "What is RAG?"
```

**Interactive mode:**
```bash
python main.py --interactive
```

## 📁 Project Structure

```
rag_project/
├── src/
│   ├── __init__.py
│   ├── document_processor.py  # Document loading and chunking
│   ├── vector_store.py        # Vector database management
│   ├── llm_provider.py        # LLM integration
│   └── rag_engine.py          # Main RAG orchestration
├── data/                      # Place your documents here
│   ├── sample1.txt
│   ├── sample2.txt
│   └── sample3.txt
├── chroma_db/                 # Vector database (auto-created)
├── app.py                     # Streamlit web interface
├── main.py                    # CLI interface
├── config.py                  # Configuration
├── requirements.txt           # Dependencies
└── README.md                  # This file
```

## 📝 Adding Your Own Documents

1. Place your documents (`.txt` or `.pdf` files) in the `data/` directory
2. Run the ingestion process:
   - Via web UI: Click "Ingest Documents" in the sidebar
   - Via CLI: `python main.py --ingest`

## ⚙️ Configuration

Edit `config.py` to customize:

- **Chunk size**: Default 1000 characters
- **Chunk overlap**: Default 200 characters
- **Embedding model**: Default `sentence-transformers/all-MiniLM-L6-v2`
- **Top K results**: Default 3 documents
- **LLM provider**: Default Ollama

## 🔧 Troubleshooting

### Ollama not working
- Make sure Ollama is installed and running: `ollama serve`
- Check if the model is downloaded: `ollama list`
- Pull the model if needed: `ollama pull llama2`

### No documents found
- Ensure documents are in the `data/` directory
- Check file formats (supported: `.txt`, `.pdf`)
- Verify file permissions

### Memory issues
- Reduce chunk size in `config.py`
- Use a smaller embedding model
- Process fewer documents at once

## 🧪 Example Usage

```python
from src.rag_engine import RAGEngine

# Initialize
rag = RAGEngine()

# Ingest documents
rag.ingest_documents()

# Query
result = rag.query("What is RAG?")
print(result["answer"])
print(result["sources"])
```

## 🛠️ Tech Stack

- **LangChain**: Framework for building LLM applications
- **ChromaDB**: Vector database for embeddings
- **Sentence Transformers**: Embedding models
- **Streamlit**: Web interface
- **Ollama/OpenAI/Anthropic**: Language models

## 📄 License

MIT License - feel free to use this project for your own purposes!

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or issues, please open an issue on GitHub.

---

**Built with ❤️ using LangChain, ChromaDB, and Streamlit**

