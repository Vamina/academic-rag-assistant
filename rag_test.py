import os 
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains import RetrievalQA

load_dotenv()

#load the database 
embeddings = HuggingFaceEmbeddings(model_name= "all-MiniLM-L6-v2")
vector_db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)

#Set up the brain 
llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview", 
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

#Connect them 
qa_chain = RetrievalQA.from_chain_type(
    llm=llm, 
    chain_type="stuff", 
    retriever=vector_db.as_retriever(search_kwargs={"k":3}),
    return_source_documents=True
)

#Ask a machine learning question
query ="Based on the documents, tell me the difference between Decision Tree and Random Forest"

print("\n Searching through the ML notes")
response = qa_chain.invoke({"query": query})

#Clean output - hide the signature
print("\n Assistant's answer:")
print("-" * 30)
print(response["result"])
print("-" * 30)

#Citations - required in the project 
print("\n Sources found in your PDFs")
for i, doc in enumerate(response["source_documents"]):
    filename = os.path.basename(doc.metadata.get("source", "Unknown"))
    page = doc.metadata.get("page", "N/A")
    print(f"{i+1}. {filename} (Page{page})")