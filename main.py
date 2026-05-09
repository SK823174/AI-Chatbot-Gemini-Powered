import streamlit as st
from main_logic import get_gemini_response

# Setting up of page
st.set_page_config(page_title=" AI chat Bot", page_icon="🤖")
st.title("🤖 Simple Gemini Chatbot")
st.write("Welcome, Type a message below to talk to the AI.")

# Initializing the message list in the 'session_state' so that  they don't disappear
if "message_list" not in st.session_state:
    st.session_state.message_list = []

# Mesaages are  displayed
for msg in st.session_state.message_list:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Say hello...")

if user_input:
    #Showing message to the user
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.message_list.append({"role": "user", "content": user_input})
    answer = get_gemini_response(user_input)
    #Showing response from the AI
    with st.chat_message("assistant"):
        st.write(answer)
    st.session_state.message_list.append({"role": "assistant", "content": answer})