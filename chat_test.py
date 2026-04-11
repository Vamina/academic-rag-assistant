import os 
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI 


load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview", 
    google_api_key=os.getenv("GOOGLE_API_KEY")
)


try: 
    response = llm.invoke("Quick test: What is gradient descent in Machine Learning?")
    print("\n SUCCESSFUL CONNECTION!")
    print(f"Gemini says: {response.content}")
except Exception as e : 
    print(f"\n ERROR {e}")

