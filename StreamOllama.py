import streamlit as st
import ollama

# Page setup
st.set_page_config(
    page_title="Ollama Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("Ollama AI Chatbot")

# Session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old chats
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Function for streaming response
def stream_ollama(prompt):

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant message box
    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        full_response = ""

        # Stream from Ollama
        stream = ollama.chat(
            model="llama3",
            messages=st.session_state.messages,
            stream=True
        )

        for chunk in stream:

            content = chunk["message"]["content"]

            full_response += content

            # Live update
            message_placeholder.markdown(full_response + "▌")

        # Final response
        message_placeholder.markdown(full_response)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response
    })

# User input
prompt = st.chat_input("Type your message...")

if prompt:
    stream_ollama(prompt)