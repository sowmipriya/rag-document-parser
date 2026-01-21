# 🚀 Quick Start Guide

Get your RAG application running in 5 minutes!

## Step 1: Install Dependencies

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

## Step 2: Set Up LLM (Choose One)

### Option A: Ollama (Easiest - No API Key Needed)

1. Install Ollama: https://ollama.ai
2. Pull a model:
   ```bash
   ollama pull llama2
   # or
   ollama pull mistral
   ```
3. Make sure Ollama is running:
   ```bash
   ollama serve
   ```

### Option B: OpenAI

```bash
export OPENAI_API_KEY=your_key_here
export LLM_PROVIDER=openai
```

### Option C: Anthropic

```bash
export ANTHROPIC_API_KEY=your_key_here
export LLM_PROVIDER=anthropic
```

## Step 3: Run the Application

### Web Interface (Recommended)

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

### Command Line

```bash
# Ingest sample documents
python main.py --ingest

# Ask a question
python main.py --query "What is RAG?"

# Or use interactive mode
python main.py --interactive
```

## Step 4: Add Your Own Documents

1. Place `.txt` or `.pdf` files in the `data/` directory
2. Click "Ingest Documents" in the web UI or run `python main.py --ingest`
3. Start asking questions!

## Troubleshooting

**"No module named 'langchain'"**
- Make sure you activated your virtual environment
- Run `pip install -r requirements.txt` again

**"Ollama connection error"**
- Make sure Ollama is running: `ollama serve`
- Check if model is downloaded: `ollama list`

**"No documents found"**
- Check that files are in the `data/` directory
- Supported formats: `.txt`, `.pdf`

That's it! You're ready to use RAG! 🎉

