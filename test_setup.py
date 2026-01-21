"""
Simple test script to verify the RAG setup is working correctly
"""
import sys
from pathlib import Path

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    try:
        import langchain
        print("✓ LangChain imported successfully")
    except ImportError as e:
        print(f"✗ LangChain import failed: {e}")
        return False
    
    try:
        import chromadb
        print("✓ ChromaDB imported successfully")
    except ImportError as e:
        print(f"✗ ChromaDB import failed: {e}")
        return False
    
    try:
        import streamlit
        print("✓ Streamlit imported successfully")
    except ImportError as e:
        print(f"✗ Streamlit import failed: {e}")
        return False
    
    try:
        from sentence_transformers import SentenceTransformer
        print("✓ Sentence Transformers imported successfully")
    except ImportError as e:
        print(f"✗ Sentence Transformers import failed: {e}")
        return False
    
    return True

def test_config():
    """Test if configuration is accessible"""
    print("\nTesting configuration...")
    try:
        import config
        print(f"✓ Config loaded")
        print(f"  - Data directory: {config.DATA_DIR}")
        print(f"  - Vector DB directory: {config.VECTOR_DB_DIR}")
        print(f"  - LLM Provider: {config.LLM_PROVIDER}")
        return True
    except Exception as e:
        print(f"✗ Config test failed: {e}")
        return False

def test_data_directory():
    """Test if data directory exists and has files"""
    print("\nTesting data directory...")
    try:
        import config
        data_dir = Path(config.DATA_DIR)
        if not data_dir.exists():
            print(f"✗ Data directory does not exist: {data_dir}")
            return False
        
        files = list(data_dir.glob("*.txt")) + list(data_dir.glob("*.pdf"))
        if files:
            print(f"✓ Found {len(files)} document(s) in data directory:")
            for f in files:
                print(f"  - {f.name}")
        else:
            print("⚠ No documents found in data directory (this is okay for initial setup)")
        
        return True
    except Exception as e:
        print(f"✗ Data directory test failed: {e}")
        return False

def test_llm_provider():
    """Test LLM provider initialization"""
    print("\nTesting LLM provider...")
    try:
        from src.llm_provider import LLMProvider
        provider = LLMProvider()
        if provider.llm is None:
            print(f"⚠ LLM provider '{provider.provider}' not initialized")
            print("  This is okay if you haven't set up your LLM yet")
            if provider.provider == "ollama":
                print("  Make sure Ollama is running: ollama serve")
        else:
            print(f"✓ LLM provider '{provider.provider}' initialized successfully")
        return True
    except Exception as e:
        print(f"✗ LLM provider test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("RAG Application Setup Test")
    print("=" * 50)
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Configuration", test_config()))
    results.append(("Data Directory", test_data_directory()))
    results.append(("LLM Provider", test_llm_provider()))
    
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{name}: {status}")
        if not result:
            all_passed = False
    
    if all_passed:
        print("\n🎉 All tests passed! Your RAG application is ready to use.")
        print("\nNext steps:")
        print("  1. Add documents to the data/ directory")
        print("  2. Run: python main.py --ingest")
        print("  3. Run: streamlit run app.py")
    else:
        print("\n⚠ Some tests failed. Please check the errors above.")
        print("Make sure you've installed all dependencies: pip install -r requirements.txt")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

