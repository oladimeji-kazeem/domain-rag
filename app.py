import streamlit as st
from langchain.vectorstores import Chroma
from sentence_transformers import SentenceTransformer

st.set_page_config(page_title="Domain LLM Demo")
st.title("Domain-Specific LLM Demo (Contracts / Finance)")

uploaded_file = st.file_uploader("Upload a document", type=["txt"])
query = st.text_input("Ask a question about the document")

# Load RAG vector store
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
vectordb = Chroma(persist_directory="vectordb", embedding_function=embedding_model)

if uploaded_file:
    doc_text = uploaded_file.read().decode("utf-8")
    st.write("Document loaded.")

if uploaded_file and query:
    # Search top 3 relevant chunks
    results = vectordb.similarity_search(query, k=3)
    st.subheader("Top results from your document:")
    for i, r in enumerate(results, 1):
        st.write(f"**Result {i}:** {r.page_content[:500]} ...")
