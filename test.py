from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Use the EXACT name you have in app.py
model_name = "all-MiniLM-L6-v2" 
embeddings = HuggingFaceEmbeddings(model_name=model_name)
vector_db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)

# Check the collection
data = vector_db.get()
print(f"--- DATABASE STATUS ---")
print(f"Number of chunks found: {len(data['ids'])}")
if len(data['ids']) > 0:
    print(f"First chunk preview: {data['documents'][0][:100]}...")
    print(f"Metadata preview: {data['metadatas'][0]}")