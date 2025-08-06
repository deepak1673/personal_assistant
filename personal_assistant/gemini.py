import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    google_api_key=api_key,  
    temperature=0.3,
    max_output_tokens=100
)

def get_command_from_gemini(user_input):
    prompt = f"""
You are a helpful assistant on a Windows computer.
Based on the following user instruction, generate a safe Windows command that can be run using os.system() in Python.
Only return the command. Do NOT explain anything.

User: "{user_input}"
"""
    try:
        response = llm.invoke(prompt)
        return response.content.strip()
    except Exception as e:
        print("Gemini Error:", str(e))
        return "GEMINI_QUOTA_EXCEEDED"
