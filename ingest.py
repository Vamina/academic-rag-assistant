import os
import shutil
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma 
from langchain_huggingface import HuggingFaceEmbeddings

# Clean existing database
if os.path.exists("./chroma_db"):
    shutil.rmtree("./chroma_db")

#Load all PDFs from the data folder (now: pfd of statistics class)
loader = DirectoryLoader("./data", glob="./*.pdf", loader_cls=PyPDFLoader)
docs = loader.load()

#Split the text into chuncks 
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = text_splitter.split_documents(docs)

#Create the vector database using free embeddings 
embeddings = HuggingFaceEmbeddings(model_name= "all-MiniLM-L6-v2")

vector_db= Chroma.from_documents(
    documents=chunks, 
    embedding=embeddings, 
    persist_directory="./chroma_db"
)

print(f"Created {len(chunks)} chuncks and saved them to ./chroma_db")