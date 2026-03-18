from langchain_openai import ChatOpenAI
from scraper import load_website
from vector_store import create_vector_store
import os

url = "https://datacrumbs.org/"

website_text = load_website(url)

vectorstore = create_vector_store(website_text)

retriever = vectorstore.as_retriever()


llm = ChatOpenAI(model="gpt-4o-mini")


def ask_question(question):

    docs = retriever.get_relevant_documents(question)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
Answer the question based on the context.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content