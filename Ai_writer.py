#You give it a topic or a few keywords (like “benefits of yoga” or “new phone features”).

#The AI thinks and writes sentences just like a human would.

#It can create different types of writing, such as:

#>>  Blog posts – for websites or articles

#>>  Essays – for school or college work

#>>  Product descriptions – for online stores

import google.generativeai as genai
from dotenv import load_dotenv
import os
import streamlit

# Load API key from .env file
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Create the AI model
model = genai.GenerativeModel("gemini-2.5-flash")

# Ask user for type of writing
print("Welcome to AI Writer!")
content_type = input("What do you want to write? (blog/essay/product description): ")
topic = input("Enter the topic: ")

# Create a custom prompt
prompt = f"Write a {content_type} about {topic} in a simple and interesting way."

# Generate content
response = model.generate_content(prompt)

# Display output
print("\n📝 Generated Content:\n")
print(response.text)
