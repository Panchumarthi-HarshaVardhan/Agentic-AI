from dotenv import load_dotenv
load_dotenv()
import os

from typing import TypedDict, Annotated
import streamlit as st
from graphviz import Digraph
from langgraph.graph import START,END,StateGraph
from langgraph.graph.message import add_messages
from typing import Annotated,TypedDict
from streamlit import set_page_config
from langchain_groq import chatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import time

st.set_page_config(
    page_title="Langgraph Simulation",
    layout="Wide"
)
st.title("Langgraph simulation")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.warning("Enter the api key")
    st.stop()
    
os.environ["GROQ_API_KEY"] = api_key


class State(TypedDict):
    messages.Annotated[list, add_messages]
    
llm = chatGroq(
    groq_api_key = api_key,
    model_name = "llama-3.3-70b-versatile",
    temperature = 0.7
)

def chatbot(state : State):
    response = llm.invoke(state["messages"])
    return{
        "messages" : [response]
    }

workflow = StateGraph(State)

workflow.add_node("Userprompt", Userprompt)
workflow.add_edge("Userprompt", "Ai agent")
workflow.add_edge("Ai agent", "llm")
workflow.add_edge("llm", "langchain")
workflow.add_edge("langchain", "output")
workflow.add_edge("output", "end")

def draw_graph(active_node = None):
    graph = Digraph
    startcolour = "lightgreen" if active_node == "START" else "lightgray"
    botcolour = "yellow" if active_node == "chatbot" else "lightgray"
    end_colour = "red" if active_node == "End" else "lightgray"
    
    graph.node(
        "START",
        
    )
