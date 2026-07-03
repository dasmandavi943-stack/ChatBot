import streamlit as st
from groq import Groq
import os

# 🔐 Set your API key safely
# api_key = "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"

api_key = os.getenv("GROQ_API_KEY")

llm = Groq(api_key=api_key)

st.set_page_config(page_title="Groq Chatbot", page_icon="🤖")

st.title("🤖 Groq QnA Bot")

# 🧠 Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 🔄 Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# 💬 Show previous messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

# 📝 User input
query = st.chat_input("Ask me anything...")

if query:
    # Show user message
    st.chat_message("user").markdown(query)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    # Get response from model (with history)
    res = llm.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=st.session_state.messages
    )

    answer = res.choices[0].message.content

    # Show bot response
    st.chat_message("assistant").markdown(answer)

    # Save bot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
