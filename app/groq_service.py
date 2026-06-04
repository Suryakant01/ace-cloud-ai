import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Initialize official Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_text(text: str) -> str:
    """Sends text to Groq Llama-3 for summarization."""
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a highly efficient AI summarizer. Extract the 3 most important bullet points from the user's text."
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error during AI processing: {str(e)}"