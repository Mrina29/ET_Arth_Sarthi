

import streamlit as st
from agent import money_mentor_agent
from langchain_core.messages import HumanMessage
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

st.set_page_config(page_title="ET Arth-Sarthi", page_icon="📈")

st.title("📈 ET Arth-Sarthi: AI Money Mentor")
st.markdown("Your autonomous financial advisor. Ask me to calculate your taxes or plan your FIRE (Retire Early) SIPs!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages =[]

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("E.g., I earn 12 Lakhs. Which tax regime is better?"):
    # Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Executing LangGraph Agentic Workflow..."):
            
            # --- LANGGRAPH INVOCATION ---
            inputs = {"messages": [HumanMessage(content=prompt)]}
            response_obj = money_mentor_agent.invoke(inputs)
            
            # Extract the final AI text from the LangGraph response
            final_response = response_obj["messages"][-1].content
            st.markdown(final_response)
    
    # Add assistant response to history
    st.session_state.messages.append({"role": "assistant", "content": final_response})