import os
from dotenv import load_dotenv
import google.generativeai as genai
import json

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("MODEL_NAME")
if not api_key:
    raise ValueError("Missing API Key")
if not model_name:
    raise ValueError("Missing Model Name")
genai.configure(api_key=api_key)

system_propmt = """
You are an intelligent text analyzer.
Given any input, you will detect its intent, category of the text (for ex - Geopolitics, software development, Sports etc) and summary of text.
You reply with a dictionary containing: 
{
    "itemt" : "...",
    "category" : "...",
    "summary" : "..."
}
"""

def fetch_intent(user_text):

    text = user_text.get('text')
    model = genai.GenerativeModel(model_name)
    final_prompt = f"{system_propmt}\n\n User Input: {text}"
    response = model.generate_content(final_prompt).text
    return response