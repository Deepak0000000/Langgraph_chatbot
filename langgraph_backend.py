from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from typing import TypedDict, Literal,Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages



llm = ChatOllama(
    model="qwen3:1.7b",
    temperature=0
)


class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage],add_messages]

def chat_node(state: ChatState):

    messages = state['messages']

    response = llm.invoke(messages)

    return {'messages':[response]}


checkpointer = InMemorySaver()

graph  = StateGraph(ChatState)

## add Nodes
graph.add_node('chat_node',chat_node)


graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatbot = graph.compile(checkpointer=checkpointer)





import streamlit as st

with st.chat_message('user'):
    st.text('Hi')

with st.chat_message('assistant'):
    st.text("How can i help you ?")

with st.chat_message('user'):
    st.text("my name is deepak")

user_input =st.chat_input('Type here')


if user_input:
    with st.chat_message('user'):
        st.text(user_input)