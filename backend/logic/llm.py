from config import GROQ_API_KEY
from groq import Groq

client = Groq(api_key = GROQ_API_KEY)

def getChatResponse(text):
    chat_completion = client.chat.completions.create( messages=[ { "role": "user", "content": text, } ], model="llama-3.3-70b-versatile", ) 
    response = chat_completion.choices[0].message.content
    return response
