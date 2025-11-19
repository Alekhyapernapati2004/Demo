import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
#load environment
load_dotenv()
#configure gemini api
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

#streamlit ui
st.title("simple gen ai generator")
st.write("generate creative text using gemini model")
st.success("thank you")
st.balloons()