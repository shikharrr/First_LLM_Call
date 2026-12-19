import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY not found. Add it to your .env file.")
    st.stop()

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-20b"
SYSTEM_PROMPT = {"role": "system", "content": "You are a helpful AI assistant"}

st.title("Chatbot using Groq")

# Memory: session_state survives Streamlit's re-runs
if "messages" not in st.session_state:
    st.session_state.messages = [SYSTEM_PROMPT]

# Sidebar
with st.sidebar:
    if st.button("New chat"):
        st.session_state.messages = [SYSTEM_PROMPT]
        st.rerun()

# Show the history (skip the system message)
for m in st.session_state.messages:
    if m["role"] != "system":
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

# Handle new input
if prompt := st.chat_input("Ask something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        def stream_reply():
            stream = client.chat.completions.create(
                model=MODEL,
                messages=st.session_state.messages,
                stream=True,
            )
            for chunk in stream:
                if chunk.choices:
                    yield chunk.choices[0].delta.content or ""

        try:
            reply = st.write_stream(stream_reply())
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            st.error(f"Something went wrong: {e}")
            st.session_state.messages.pop()  # drop the user message that got no reply