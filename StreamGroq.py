import os
from dotenv import load_dotenv
load_dotenv()
import streamlit as st

from groq import Groq

st.title("Chatbot App")

st.set_page_config(
    page_title="Groqq",
    page_icon=" : ) ",
    layout= "centered"
)

st.write("chat with Llama3 using groq api")

api_key = os.getenv("GROQ_API_KEY")

# AI MEMORY
if "messages" not in st.session_state:
    st.session_state.messages=[]

for mesg in st.session_state.messages:
    with st.chat_message(mesg("role")):
        st.write(mesg["content"])

user_input = st.chat_input("Type your message here...")

if user_input and api_key:
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append(
        {"role" : "user",
        "content" :user_input
        }
    )

# Client (groq)
    Client = Groq(api_key=api_key)

#GEnerate AI response

    response = Client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages = st.session_state.messages
    )
    ai_reply = response.choices[0].message.content

    with st.chat_message("assistant"):
        st.markdown(ai_reply)
    st.session_state.messages.append({
        "role":"assistant",
        "content":ai_reply
    })

if not api_key:
    st.warning("Please enter your Groq api")

