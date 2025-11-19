import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

st.title("📚 RAG Chatbot using Gen AI")
st.write("Ask questions based on your custom text data.")

# Step 1: Upload or type reference text
context_data = st.text_area("📄 Enter your reference data here:", height=150,
                            placeholder="Paste some text or notes here...")

# Step 2: User question
question = st.text_input("❓ Ask your question:")

if st.button("Get Answer"):
    if context_data and question:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"You are a helpful assistant. Use this data to answer:\n\n{context_data}\n\nQuestion: {question}"
        response = model.generate_content(prompt)
        st.success(response.text)
    else:
        st.warning("Please enter both context data and a question.")