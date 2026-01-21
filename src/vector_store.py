"""
Vector store module for managing embeddings and similarity search
"""
from typing import List, Optional
import chromadb
from chromadb.config import Settings
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
import config


class VectorStore:
    """Manages vector storage and retrieval"""
    
    def __init__(self, collection_name: str = None):
        self.collection_name = collection_name or config.COLLECTION_NAME
        self.embeddings = HuggingFaceEmbeddings(
            model_name=config.EMBEDDING_MODEL,
            model_kwargs={'device': 'cpu'}
        )
        self.vector_store = None
        self._initialize_vector_store()
    
    def _initialize_vector_store(self):
        """Initialize or load the vector store"""
        try:
            # Try to load existing vector store
            self.vector_store = Chroma(
                persist_directory=str(config.VECTOR_DB_DIR),
                embedding_function=self.embeddings,
                collection_name=self.collection_name
            )
            # Try to get document count
            try:
                count = self.vector_store._collection.count()
                print(f"Loaded existing vector store with {count} documents")
            except:
                print("Loaded existing vector store")
        except Exception as e:
            print(f"Could not load existing vector store: {e}")
            print("Will create a new one when documents are added")
    
    def add_documents(self, documents: List):
        """
        Add documents to the vector store
        
        Args:
            documents: List of document chunks to add
        """
        if not documents:
            print("No documents to add")
            return
        
        if self.vector_store is None:
            self.vector_store = Chroma.from_documents(
                documents=documents,
                embedding=self.embeddings,
                persist_directory=str(config.VECTOR_DB_DIR),
                collection_name=self.collection_name
            )
        else:
            self.vector_store.add_documents(documents)
            # Persist is handled automatically in newer versions, but we'll try it
            try:
                self.vector_store.persist()
            except AttributeError:
                pass  # persist() not available in this version
        
        print(f"Added {len(documents)} documents to vector store")
    
    def similarity_search(self, query: str, k: int = None) -> List:
        """
        Perform similarity search
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of similar documents
        """
        if self.vector_store is None:
            return []
        
        k = k or config.TOP_K_RESULTS
        results = self.vector_store.similarity_search(query, k=k)
        return results
    
    def similarity_search_with_score(self, query: str, k: int = None) -> List:
        """
        Perform similarity search with scores
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of tuples (document, score)
        """
        if self.vector_store is None:
            return []
        
        k = k or config.TOP_K_RESULTS
        results = self.vector_store.similarity_search_with_score(query, k=k)
        return results
    
    def get_retriever(self, k: int = None):
        """
        Get a retriever object for the vector store
        
        Args:
            k: Number of results to return
            
        Returns:
            Retriever object
        """
        if self.vector_store is None:
            return None
        
        k = k or config.TOP_K_RESULTS
        return self.vector_store.as_retriever(search_kwargs={"k": k})
    
    def delete_collection(self):
        """Delete the current collection"""
        if self.vector_store is not None:
            try:
                chroma_client = chromadb.Client(Settings(
                    persist_directory=str(config.VECTOR_DB_DIR)
                ))
                chroma_client.delete_collection(name=self.collection_name)
                self.vector_store = None
                print(f"Deleted collection: {self.collection_name}")
            except Exception as e:
                print(f"Error deleting collection: {e}")

