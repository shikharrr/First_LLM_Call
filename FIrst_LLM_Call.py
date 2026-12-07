import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API Error")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"
messages = [
        {
        "role": "system", 
        "content": "You are a helpfull AI assistant"
        }
    ]

while True:
    prompt = input("You:")

    if prompt.strip().lower() in ("exit", "quit", "thank you"):
        print("AI: You're welcome! Goodbye.")
        break

    messages.append({
        "role":"user",
        "content":prompt
    })
    
    response = client.chat.completions.create(model=model, messages=messages)
    #adding memory
    messages.append({
            "role":"assistant",
            "content":response.choices[0].message.content
        })
    
    print(f"AI :{response.choices[0].message.content}\n")
    print("-----------")

    
    
