import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Configure
genai.configure(api_key=API_KEY)

# Select model
model = genai.GenerativeModel("gemini-3.6-flash")

def ask_gemini(prompt):
    """
    Send prompt to Gemini and return response.
    """
    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"Error: {e}"