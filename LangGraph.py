import streamlit as st
from graphviz import Digraph

def create_graph():
    graph = Digraph()
    graph.node('A', 'node A')
    graph.node('B', 'node B')
    graph.node('C', 'node C')
    graph.edge('A','B',label='Edge A-B')
    graph.edge('C','B',label='Edge C-B')
    graph.edge('B','A',label='Edge B-A')
    
    return graph

def main():
    st.title("Graph viz")
    graph = create_graph()
    st.graphviz_chart(graph)
    
if __name__ =="__main__":
    main()