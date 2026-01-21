"""
Document processing module for loading and chunking documents
"""
from pathlib import Path
from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import TextLoader, PyPDFLoader
import config


class DocumentProcessor:
    """Handles document loading and chunking"""
    
    def __init__(self, chunk_size: int = None, chunk_overlap: int = None):
        self.chunk_size = chunk_size or config.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or config.CHUNK_OVERLAP
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
        )
    
    def load_documents(self, directory: Path = None) -> List:
        """
        Load documents from a directory
        
        Args:
            directory: Path to directory containing documents
            
        Returns:
            List of loaded documents
        """
        if directory is None:
            directory = config.DATA_DIR
        
        documents = []
        
        # Load text files
        text_files = list(directory.glob("*.txt"))
        for file_path in text_files:
            try:
                loader = TextLoader(str(file_path), encoding='utf-8')
                docs = loader.load()
                documents.extend(docs)
            except Exception as e:
                print(f"Error loading {file_path}: {e}")
        
        # Load PDF files
        pdf_files = list(directory.glob("*.pdf"))
        for file_path in pdf_files:
            try:
                loader = PyPDFLoader(str(file_path))
                docs = loader.load()
                documents.extend(docs)
            except Exception as e:
                print(f"Error loading {file_path}: {e}")
        
        return documents
    
    def chunk_documents(self, documents: List) -> List:
        """
        Split documents into chunks
        
        Args:
            documents: List of documents to chunk
            
        Returns:
            List of document chunks
        """
        if not documents:
            return []
        
        chunks = self.text_splitter.split_documents(documents)
        print(f"Split {len(documents)} documents into {len(chunks)} chunks")
        return chunks
    
    def process_directory(self, directory: Path = None) -> List:
        """
        Load and chunk all documents in a directory
        
        Args:
            directory: Path to directory containing documents
            
        Returns:
            List of document chunks
        """
        documents = self.load_documents(directory)
        chunks = self.chunk_documents(documents)
        return chunks

