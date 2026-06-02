import os
from dotenv import load_dotenv
load_dotenv()
from groq import Groq

api = os.getenv("GROQ_API_KEY")

Client = Groq(api_key=api)

while True:
    prompt = input("enter prompt")
    if prompt.lower() == 'exit':
        print("Exiting the chat")
        break
    response = Client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

