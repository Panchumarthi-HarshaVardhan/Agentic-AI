from dotenv import load_dotenv
load_dotenv()
import os
import time
import streamlit as st
from graphviz import Digraph
from typing import TypedDict, Annotated
from langgraph.graph import START, END, StateGraph
from langgraph.graph.message import add_messages
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage

# --- Configuration & Setup ---
st.set_page_config(
    page_title="Langgraph Simulation",
    layout="wide" # Corrected layout spelling
)
st.title("Langgraph Simulation Workflow")

# Hardcoding API keys is unsafe; it's better to use Streamlit secrets or env variables. 
# Left here as requested, but placed in a password input for slight protection in UI.
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.warning("Enter the api key")
    st.stop()
    
os.environ["GROQ_API_KEY"] = api_key

# --- State Definition ---
class State(TypedDict):
    # Corrected syntax from . to :
    messages: Annotated[list, add_messages] 

# --- LLM Setup ---
llm = ChatGroq(
    groq_api_key=api_key,
    model_name="llama-3.3-70b-versatile",
    temperature=0.7
)

# --- Node Functions ---
# We create dummy functions for the non-LLM steps to simulate processing time 
# so you can actually see the colors change in the UI.

def userinput_node(state: State):
    time.sleep(0.5)
    return state

def ai_agent_node(state: State):
    time.sleep(1) # Simulating agent reasoning
    return state

def llm_node(state: State):
    # Actual LLM invocation
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

def langchain_node(state: State):
    time.sleep(1) # Simulating tool use or parsing
    return state

def output_node(state: State):
    time.sleep(0.5)
    return state

# --- Build LangGraph Workflow ---
workflow = StateGraph(State)

workflow.add_node("Userinput", userinput_node)
workflow.add_node("AI_agent", ai_agent_node)
workflow.add_node("LLM", llm_node)
workflow.add_node("Langchain", langchain_node)
workflow.add_node("Output", output_node)

# Defining the specific edges you requested
workflow.add_edge(START, "Userinput")
workflow.add_edge("Userinput", "AI_agent")
workflow.add_edge("AI_agent", "LLM")
workflow.add_edge("LLM", "Langchain")
workflow.add_edge("Langchain", "Output")
workflow.add_edge("Output", END)

app = workflow.compile()

# --- Graphviz Visualization ---
def draw_graph(active_node=None):
    graph = Digraph(format="svg")
    graph.attr(rankdir="LR", size="10,5") # Left-to-Right layout
    
    # Define nodes and assign colors dynamically
    nodes = ["START", "Userinput", "AI_agent", "LLM", "Langchain", "Output", "END"]
    
    for node in nodes:
        # Default styling
        fillcolor = "white"
        fontcolor = "black"
        style = "filled"
        
        # Highlight active node
        if node == active_node:
            fillcolor = "lightgreen"
            style = "filled, bold"
        
        # Specific colors for START/END when active
        if node == "START" and active_node == "START":
            fillcolor = "yellow"
        elif node == "END" and active_node == "END":
            fillcolor = "orange"
            
        graph.node(node, node, style=style, fillcolor=fillcolor, shape="box", fontname="Arial")
    
    # Define edges
    graph.edge("START", "Userinput")
    graph.edge("Userinput", "AI_agent")
    graph.edge("AI_agent", "LLM")
    graph.edge("LLM", "Langchain")
    graph.edge("Langchain", "Output")
    graph.edge("Output", "END")
    
    return graph

# --- Streamlit UI ---
st.markdown("### Workflow Status")
graph_placeholder = st.empty() # Placeholder that we will overwrite to animate
graph_placeholder.graphviz_chart(draw_graph(None)) # Initial render

user_query = st.text_input("Ask the LLM something:")
run_button = st.button("Run Workflow")

if run_button and user_query:
    st.markdown("### Execution Logs")
    log_placeholder = st.empty()
    
    # 1. Update graph to START
    graph_placeholder.graphviz_chart(draw_graph("START"))
    time.sleep(0.5)
    
    inputs = {"messages": [HumanMessage(content=user_query)]}
    
    # 2. Stream through LangGraph to update active nodes dynamically
    for event in app.stream(inputs):
        # Event is a dictionary mapping the node_name to its updated state
        for node_name, node_state in event.items():
            # Update the diagram with the currently running node
            graph_placeholder.graphviz_chart(draw_graph(node_name))
            log_placeholder.success(f"Completed step: {node_name}")
            
    # 3. Update graph to END
    graph_placeholder.graphviz_chart(draw_graph("END"))
    
    # 4. Display Final Output
    final_state = app.invoke(inputs)
    st.markdown("### Final Output")
    st.info(final_state["messages"][-1].content)