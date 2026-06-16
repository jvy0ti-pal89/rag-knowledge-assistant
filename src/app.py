import streamlit as st
import requests

st.set_page_config(page_title="RAG Knowledge Assistant", page_icon="🤖")
st.title("🤖 RAG Knowledge Assistant - Chat with your Documents (Powered by Gemini)")

# Standardized URL variable
API_URL = "http://127.0.0.1:8000/chat"

# Fixed key naming consistency to 'chat_history'
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous messages from log
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User text input block
if user_query := st.chat_input("Ask a question about your documents..."):
    with st.chat_message("user"):
        st.markdown(user_query)
    st.session_state.chat_history.append({"role": "user", "content": user_query})

    with st.chat_message("assistant"):
        def generate_stream():
            # Use API_URL consistently
            response = requests.post(API_URL, json={"question": user_query}, stream=True, timeout=60)
            if response.status_code == 200:
                for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
                    if chunk:
                        yield chunk
            else:
                yield f"Error: Received status code {response.status_code}"

        # Dynamic screen writer
        full_response = st.write_stream(generate_stream())
        
    st.session_state.chat_history.append({"role": "assistant", "content": full_response})