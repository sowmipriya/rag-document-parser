"""
Main RAG engine that orchestrates retrieval and generation
"""
from typing import List, Optional
from src.document_processor import DocumentProcessor
from src.vector_store import VectorStore
from src.llm_provider import LLMProvider
import config


class RAGEngine:
    """Main RAG engine that combines retrieval and generation"""
    
    def __init__(self, llm_provider: str = None):
        self.document_processor = DocumentProcessor()
        self.vector_store = VectorStore()
        self.llm_provider = LLMProvider(llm_provider or config.LLM_PROVIDER)
    
    def ingest_documents(self, directory: str = None):
        """
        Ingest documents into the vector store
        
        Args:
            directory: Path to directory containing documents
        """
        print("Processing documents...")
        chunks = self.document_processor.process_directory(directory)
        
        if chunks:
            print("Adding documents to vector store...")
            self.vector_store.add_documents(chunks)
            print("Document ingestion complete!")
        else:
            print("No documents found to ingest")
    
    def query(self, question: str, k: int = None) -> dict:
        """
        Query the RAG system
        
        Args:
            question: User's question
            k: Number of documents to retrieve
            
        Returns:
            Dictionary with answer, sources, and retrieved documents
        """
        if self.vector_store.vector_store is None:
            return {
                "answer": "No documents have been ingested yet. Please ingest documents first.",
                "sources": [],
                "retrieved_docs": []
            }
        
        # Retrieve relevant documents
        k = k or config.TOP_K_RESULTS
        retrieved_docs = self.vector_store.similarity_search(question, k=k)
        
        # Combine context from retrieved documents
        context = "\n\n".join([doc.page_content for doc in retrieved_docs])
        
        # Generate answer using LLM
        answer = self.llm_provider.generate(question, context)
        
        # Extract sources
        sources = []
        for doc in retrieved_docs:
            source = doc.metadata.get('source', 'Unknown')
            sources.append(source)
        
        return {
            "answer": answer,
            "sources": list(set(sources)),  # Remove duplicates
            "retrieved_docs": retrieved_docs
        }
    
    def get_retriever(self, k: int = None):
        """Get a retriever for the vector store"""
        return self.vector_store.get_retriever(k)

