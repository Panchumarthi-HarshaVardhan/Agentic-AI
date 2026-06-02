import os
from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from groq import Groq

# Page config
st.set_page_config(
    page_title="Groqq",
    page_icon=":)",
    layout="centered"
)

st.title("Chatbot App")
st.write("Chat with Llama3 using Groq API")

api_key = os.getenv("GROQ_API_KEY")

# Initialize memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for mesg in st.session_state.messages:
    with st.chat_message(mesg["role"]):
        st.markdown(mesg["content"])

# Chat input
user_input = st.chat_input("Type your message here...")

# ONLY RUN WHEN USER ENTERS MESSAGE
if user_input and api_key:

    # Show user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Create Groq client
    client = Groq(api_key=api_key)

    # Generate response
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages
    )

    ai_reply = response.choices[0].message.content

    # Show AI response
    with st.chat_message("assistant"):
        st.markdown(ai_reply)

    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_reply
    })