from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "llama-3.1-8b-instant"  # Fast + multilingual (replacement for decommissioned llama3-8b-8192)

# Initialize client only if API key exists
client = None
if GROQ_API_KEY:
    try:
        client = Groq(api_key=GROQ_API_KEY)
    except Exception:
        client = None

def groq_chat(messages, max_tokens=800, temperature=0.2):
    if not client:
        return "Error: GROQ_API_KEY not configured. Please add it to your .env file."
    try:
        resp = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens
        )
        return resp.choices[0].message.content
    except Exception as e:
        return f"LLM Error: {str(e)}"
