import streamlit as st 
import os 
from dotenv import load_dotenv
from langchain_chroma import Chroma 
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains import RetrievalQA


load_dotenv()

#----- SETUP -------------
def initialize_rag():
    embeddings = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")
    vector_db = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
    llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview", 
    google_api_key=os.getenv("GOOGLE_API_KEY"), # Hand the key directly
    temperature=0.3
)

    return RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_db.as_retriever(search_kwargs={"k": 3}),
        return_source_documents=True
    )

qa_chain = initialize_rag()

#---------UI-----------


#page configuration 
st.set_page_config(page_title="Academic assistant") 
st.title("Academic Assistant")

#initialize memory  - this keeps the chat history even when the browser refreshes 
if "messages" not in st.session_state: 
    st.session_state.messages = []

#display chat history 
for message in st.session_state.messages: 
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#chat input logic 
if prompt := st.chat_input("Ask a question about classes..."):

    if prompt.strip():

    #store and display user message 
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        #generate response
        with st.chat_message("assistant"):
            with st.spinner("Searching notes..."):
                response = qa_chain.invoke({"query": prompt})
                answer = response["result"]

                st.markdown(response)

                #show the citation 
                with st.expander("View sources"):
                    for doc in response["source_documents"]:
                        st.write(f"-{os.path.basename(doc.metadata.get("source"))} (Page {doc.metadata.get("page")})")

        #store assistant response in memoyr 
        st.session_state.messages.append({"role": "assistant", "content":answer})




