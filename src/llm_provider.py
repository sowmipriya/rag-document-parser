"""
LLM provider module for different language model integrations
"""
from typing import Optional
from langchain.llms import Ollama
from langchain.chat_models import ChatOpenAI, ChatAnthropic
from langchain.schema import HumanMessage, SystemMessage
import config


class LLMProvider:
    """Manages different LLM providers"""
    
    def __init__(self, provider: str = None):
        self.provider = provider or config.LLM_PROVIDER
        self.llm = self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize the LLM based on provider"""
        if self.provider == "ollama":
            try:
                return Ollama(
                    base_url=config.OLLAMA_BASE_URL,
                    model=config.OLLAMA_MODEL,
                    temperature=0.7
                )
            except Exception as e:
                print(f"Warning: Could not initialize Ollama: {e}")
                print("Make sure Ollama is running. Install from https://ollama.ai")
                return None
        
        elif self.provider == "openai":
            if not config.OPENAI_API_KEY:
                print("Warning: OPENAI_API_KEY not set")
                return None
            return ChatOpenAI(
                openai_api_key=config.OPENAI_API_KEY,
                model_name=config.OPENAI_MODEL,
                temperature=0.7
            )
        
        elif self.provider == "anthropic":
            if not config.ANTHROPIC_API_KEY:
                print("Warning: ANTHROPIC_API_KEY not set")
                return None
            return ChatAnthropic(
                anthropic_api_key=config.ANTHROPIC_API_KEY,
                model=config.ANTHROPIC_MODEL,
                temperature=0.7
            )
        
        else:
            print(f"Unknown provider: {self.provider}")
            return None
    
    def generate(self, prompt: str, context: str = "") -> str:
        """
        Generate a response from the LLM
        
        Args:
            prompt: User's question/prompt
            context: Context from retrieved documents
            
        Returns:
            Generated response
        """
        if self.llm is None:
            return "Error: LLM not initialized. Please check your configuration."
        
        # Construct the full prompt with context
        if context:
            full_prompt = f"""Use the following context to answer the question. If the context doesn't contain enough information, say so.

Context:
{context}

Question: {prompt}

Answer:"""
        else:
            full_prompt = prompt
        
        try:
            if self.provider in ["openai", "anthropic"]:
                # Use chat format for OpenAI and Anthropic
                messages = [
                    SystemMessage(content="You are a helpful assistant that answers questions based on the provided context."),
                    HumanMessage(content=full_prompt)
                ]
                response = self.llm(messages)
                return response.content if hasattr(response, 'content') else str(response)
            else:
                # Use direct prompt for Ollama
                response = self.llm(full_prompt)
                return response if isinstance(response, str) else str(response)
        
        except Exception as e:
            error_msg = str(e)
            if "Connection refused" in error_msg or "localhost" in error_msg or "11434" in error_msg:
                return """❌ **Ollama Connection Error**

Ollama is not running. Please choose one of these options:

**Option 1: Start Ollama (if installed)**
```bash
ollama serve
```

**Option 2: Install and set up Ollama**
1. Install from https://ollama.ai
2. Pull a model: `ollama pull llama2`
3. Start Ollama: `ollama serve`

**Option 3: Use a different LLM provider**
Set environment variables:
- OpenAI: `export OPENAI_API_KEY=your_key` and `export LLM_PROVIDER=openai`
- Anthropic: `export ANTHROPIC_API_KEY=your_key` and `export LLM_PROVIDER=anthropic`

Then refresh this page."""
            return f"Error generating response: {e}"

