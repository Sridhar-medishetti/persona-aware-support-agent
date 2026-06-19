import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

DATA_PATH = "data"
VECTOR_PATH = "vectorstore/faiss_index"

documents = []

for file in os.listdir(DATA_PATH):
    if file.endswith(".md"):
        loader = TextLoader(
            os.path.join(DATA_PATH, file),
            encoding="utf-8"
        )
        documents.extend(loader.load())

splitter = RecursiveCharacterTextSplitter(
    chunk_size=700,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.from_documents(chunks, embeddings)
db.save_local(VECTOR_PATH)

print(f"Indexed {len(chunks)} chunks successfully.")