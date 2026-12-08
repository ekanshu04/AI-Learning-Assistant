import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_summary(text: str) -> str:

    if not text.strip():
        return " No text found in uploaded pdf."

    prompt = f"""
You are an AI Learning Assistant.

Summarize the following study notes.

Instructions:
1. Begin with a short overview (2-3 sentences).
2. Mention the main topics covered.
3. Explain important concepts in simple language.
4. Include important definitions.
5. Highlight important theories if present.
6. Use bullet points.
7. Keep the summary concise.

Notes:
{text}
"""
    
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=1024
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error generating summary: {str(e)}"

    