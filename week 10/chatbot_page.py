# File: chatbot_page.py
# Purpose: Streamlit presentation layer for the contextual chatbot.

import streamlit as st
from ai_assistant import AIAssistant
import random

# 1. SIMULATE DATA FETCHING
# In a real coursework, this would be a SQL query fetching live data.

def fetch_live_data_summary():
    """Simulates fetching the critical metrics for the AI context."""
    open_incidents = random.randint(5, 20)
    top_type = random.choice(["Malware", "Phishing", "Data Breach"])
    avg_severity = random.choice(["High", "Medium"])
    
    return (
        f"Total Open Incidents: {open_incidents}. "
        f"The primary threat is {top_type}. "
        f"Average current severity is {avg_severity}."
    )

# 2. INITIALIZATION AND CONTEXT INJECTION

if 'assistant' not in st.session_state:
    st.session_state.assistant = AIAssistant()
    # Fetch data and inject context ONLY on first run
    context_summary = fetch_live_data_summary()
    st.session_state.assistant.set_system_prompt(context_summary)
    st.session_state.messages = []

# 3. STREAMLIT UI

st.title("Contextual AI Assistant (Week 10)")
st.caption(f"Context loaded: {st.session_state.assistant._system_prompt[25:]}")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("Ask about the incidents or service status..."):
    # 3a. Add user message to history and display
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 3b. Send message to the contextual AI service
    response = st.session_state.assistant.send_message(prompt)

    # 3c. Add AI response to history and display
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})