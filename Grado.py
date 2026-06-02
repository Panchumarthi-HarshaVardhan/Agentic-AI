import os
from dotenv import load_dotenv
load_dotenv()
import gradio as gr
from groq import Groq

# API Key
Gapi = os.getenv("GROQ_API_KEY")

# Groq Client
client = Groq(api_key=Gapi)

# Chat Function
def chatbot(message, history):

    messages = []

    # Convert Gradio history to Groq format
    for user_msg, bot_msg in history:

        messages.append({
            "role": "user",
            "content": user_msg
        })

        messages.append({
            "role": "assistant",
            "content": bot_msg
        })

    # Current user message
    messages.append({
        "role": "user",
        "content": message
    })

    # Generate AI response
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    # Extract AI text
    ai_reply = response.choices[0].message.content

    return ai_reply

# Gradio Interface
demo = gr.ChatInterface(
    fn=chatbot,
    title="Groq Chatbot",
    description="Chat with Llama3 using Groq"
)

# Launch
demo.launch(share=True)