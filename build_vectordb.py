from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from sentence_transformers import SentenceTransformer
import os

processed_dir = "data/processed/"
documents = []

for filename in os.listdir(processed_dir):
    if filename.endswith(".txt"):
        with open(os.path.join(processed_dir, filename), 'r', encoding='utf-8') as f:
            documents.append(f.read())

# Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = text_splitter.split_text(" ".join(documents))

# Embed using free SentenceTransformer
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Create vector store
vectordb = Chroma.from_texts(chunks, embedding_model)
vectordb.persist("vectordb")
print("Vector store built and saved in 'vectordb/'")
