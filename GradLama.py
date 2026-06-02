import gradio as gr
import ollama

def chatbot(message, history):

    messages = []

    # History
    for user_msg, bot_msg in history:

        messages.append({
            "role": "user",
            "content": user_msg
        })

        messages.append({
            "role": "assistant",
            "content": bot_msg
        })

    # Current message
    messages.append({
        "role": "user",
        "content": message
    })

    # Stream response
    stream = ollama.chat(
        model="llama3.2",
        messages=messages,
        stream=True
    )

    response = ""

    for chunk in stream:

        content = chunk["message"]["content"]

        response += content

        yield response

# UI
demo = gr.ChatInterface(
    fn=chatbot,
    title="Ollama Chatbot",
    description="Chat with local Llama3 using Ollama"
)

demo.launch(share=True)