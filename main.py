"""
CLI interface for RAG Application
"""
import argparse
from pathlib import Path
from src.rag_engine import RAGEngine
import config


def main():
    parser = argparse.ArgumentParser(description="RAG Application CLI")
    parser.add_argument(
        "--ingest",
        action="store_true",
        help="Ingest documents from the data directory"
    )
    parser.add_argument(
        "--query",
        type=str,
        help="Query the RAG system"
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )
    parser.add_argument(
        "--provider",
        type=str,
        choices=["ollama", "openai", "anthropic"],
        default=config.LLM_PROVIDER,
        help="LLM provider to use"
    )
    
    args = parser.parse_args()
    
    # Initialize RAG engine
    rag_engine = RAGEngine(llm_provider=args.provider)
    
    # Ingest documents
    if args.ingest:
        print("Ingesting documents...")
        rag_engine.ingest_documents()
        print("Done!")
    
    # Query mode
    if args.query:
        print(f"\nQuery: {args.query}")
        print("-" * 50)
        result = rag_engine.query(args.query)
        print(f"\nAnswer:\n{result['answer']}")
        if result['sources']:
            print(f"\nSources:")
            for source in result['sources']:
                print(f"  - {Path(source).name}")
    
    # Interactive mode
    if args.interactive:
        print("\n" + "=" * 50)
        print("RAG Application - Interactive Mode")
        print("Type 'exit' to quit, 'ingest' to re-ingest documents")
        print("=" * 50 + "\n")
        
        while True:
            try:
                query = input("\nEnter your question: ").strip()
                
                if query.lower() == 'exit':
                    print("Goodbye!")
                    break
                
                if query.lower() == 'ingest':
                    print("Ingesting documents...")
                    rag_engine.ingest_documents()
                    continue
                
                if not query:
                    continue
                
                print("\nSearching...")
                result = rag_engine.query(query)
                
                print(f"\nAnswer:\n{result['answer']}")
                
                if result['sources']:
                    print(f"\nSources:")
                    for source in result['sources']:
                        print(f"  - {Path(source).name}")
                
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")


if __name__ == "__main__":
    main()

