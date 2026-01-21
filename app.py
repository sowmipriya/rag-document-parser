"""
Streamlit web application for RAG
"""
import streamlit as st
from pathlib import Path
from src.rag_engine import RAGEngine
import config

# Page configuration
st.set_page_config(
    page_title="RAG Application",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if 'rag_engine' not in st.session_state:
    st.session_state.rag_engine = RAGEngine()

if 'documents_ingested' not in st.session_state:
    st.session_state.documents_ingested = False

# Title
st.title("🤖 RAG Application")
st.markdown("Retrieval-Augmented Generation - Ask questions about your documents!")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    st.subheader("Document Ingestion")
    if st.button("📚 Ingest Documents", type="primary"):
        with st.spinner("Processing documents..."):
            try:
                st.session_state.rag_engine.ingest_documents()
                st.session_state.documents_ingested = True
                st.success("Documents ingested successfully!")
            except Exception as e:
                st.error(f"Error ingesting documents: {e}")
    
    if st.session_state.documents_ingested:
        st.success("✓ Documents ready")
    else:
        st.warning("⚠ Documents not ingested yet")
    
    st.divider()
    
    st.subheader("LLM Provider")
    provider = st.selectbox(
        "Select LLM Provider",
        ["ollama", "openai", "anthropic"],
        index=0
    )
    
    if provider != st.session_state.rag_engine.llm_provider.provider:
        st.session_state.rag_engine.llm_provider = st.session_state.rag_engine.llm_provider.__class__(provider)
    
    st.info(f"Current: {provider}")
    
    st.divider()
    
    st.subheader("About")
    st.markdown("""
    This RAG application allows you to:
    - Upload and process documents
    - Ask questions about your documents
    - Get AI-powered answers with source citations
    
    **Tech Stack:**
    - LangChain
    - ChromaDB
    - Sentence Transformers
    - Streamlit
    """)

# Main content area
if not st.session_state.documents_ingested:
    st.info("👆 Please ingest documents first using the sidebar button.")
    
    st.subheader("Sample Documents")
    st.markdown("""
    The application will look for documents in the `data/` directory.
    Supported formats:
    - `.txt` files
    - `.pdf` files
    
    You can add your own documents to the `data/` folder and click 'Ingest Documents'.
    """)
    
    # Show sample documents if they exist
    data_dir = Path(config.DATA_DIR)
    if data_dir.exists():
        files = list(data_dir.glob("*"))
        if files:
            st.write("**Found files:**")
            for file in files:
                st.write(f"- {file.name}")

else:
    # Query interface
    st.subheader("💬 Ask a Question")
    
    # Query input
    query = st.text_input(
        "Enter your question:",
        placeholder="e.g., What is the main topic discussed in the documents?",
        key="query_input"
    )
    
    # Number of results slider
    num_results = st.slider("Number of documents to retrieve", 1, 10, 3)
    
    if st.button("🔍 Search", type="primary") or query:
        if query:
            with st.spinner("Searching and generating answer..."):
                try:
                    result = st.session_state.rag_engine.query(query, k=num_results)
                    
                    # Display answer
                    st.subheader("📝 Answer")
                    st.write(result["answer"])
                    
                    # Display sources
                    if result["sources"]:
                        st.subheader("📚 Sources")
                        for i, source in enumerate(result["sources"], 1):
                            st.write(f"{i}. {Path(source).name}")
                    
                    # Display retrieved documents
                    with st.expander("🔍 View Retrieved Documents"):
                        for i, doc in enumerate(result["retrieved_docs"], 1):
                            st.markdown(f"**Document {i}** (Source: {Path(doc.metadata.get('source', 'Unknown')).name})")
                            st.text_area(
                                f"Content {i}",
                                doc.page_content,
                                height=150,
                                key=f"doc_{i}",
                                label_visibility="collapsed"
                            )
                            st.divider()
                
                except Exception as e:
                    st.error(f"Error processing query: {e}")
                    st.exception(e)
        else:
            st.info("Please enter a question to search.")

# Footer
st.divider()
st.markdown(
    "<div style='text-align: center; color: gray;'>Built with ❤️ using LangChain, ChromaDB, and Streamlit</div>",
    unsafe_allow_html=True
)

