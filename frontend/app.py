import streamlit as st
import requests
st.title("Datacrumbs AI Chatbot")

question = st.text_input("Ask a question about Datacrumbs")

if st.button("Ask"):

    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"question": question}
    )

    data = response.json()

    st.write("Answer:")
    st.write(data["answer"])