import streamlit as st 

#page configuration 
st.set_page_config(page_title="AI project assistant") 
st.title("Academic Assistant")
st.info("The RAG system will be integrated here") 

#initialize memory  - this keeps the chat history even when the browser refreshes 
if "messages" not in st.session_state: 
    st.session_state.messages = []

#display chat history 
for message in st.session_state.messages: 
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#chat input logic 
if prompt := st.chat_input("Ask a question..."):
    #store and display user message 
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

#placeholder for the assistant's response 
with st.chat_message("assistant"):
    #this is where wi will eventually call the rag 
    response = f"You said: {prompt}. I will answer you when I will have a brain"
    st.markdown(response)

#store assistant response in memoyr 
st.session_state.messages.append({"role": "assistant", "content":response})

