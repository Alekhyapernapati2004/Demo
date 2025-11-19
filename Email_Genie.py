import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Use the latest model
model = genai.GenerativeModel("gemini-2.5-flash")

print("📧 Welcome to Email Genie!")
receiver = input("Who is this email for? (e.g., teacher, manager, friend): ")
purpose = input("What is the purpose of the email? (e.g., leave request, thank you, meeting reminder): ")

# Create the prompt
prompt = f"Write a polite and professional email to my {receiver} about {purpose}. Include a subject line and proper closing."

# Generate the email
response = model.generate_content(prompt)

# Display result
print("\n✨ Generated Email:\n")
print(response.text)
