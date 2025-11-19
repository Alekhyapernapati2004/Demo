import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

st.title("🧩 AI Code Reviewer using Gen AI")
st.write("Paste your code below and get AI-based review & feedback.")

# Input code
user_code = st.text_area("💻 Paste your Python code here:", height=200)

if st.button("Review Code"):
    if user_code:
        model = genai.GenerativeModel("gemini-2.5-flash")
        prompt = f"""You are an expert code reviewer.
        Analyze this Python code and provide:
        1. Code quality feedback
        2. Possible improvements
        3. Any errors or optimization suggestions.
        Code:
        {user_code}
        """
        response = model.generate_content(prompt)
        st.info(response.text)
    else:
        st.warning("Please paste your code before reviewing.")