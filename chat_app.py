
import streamlit as st # type: ignore

st.set_page_config(page_title="Local Chat App", page_icon="💬")

st.title("💬 Local ChatGPT-style App")
st.caption("No external LLMs or APIs are used. Responses are generated locally.")

def generate_mock_response(user_message):
    message = user_message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! I am a local mock assistant."
    elif "streamlit" in message:
        return "Streamlit is a Python library used to build interactive web apps easily."
    elif "python" in message:
        return "Python is a popular programming language used for web apps, AI, data, and automation."
    elif "api" in message or "llm" in message:
        return "This project does not use any external API or LLM. The response is generated locally."
    elif "how are you" in message:
       return "I am functioning locally and working correctly."
    elif "bye" in message:
        return "Goodbye! Thanks for testing the app."
    elif "name" in message:
        return "I am a mock local assistant built with Streamlit."
    else:
        return f"You said: {user_message}. This is a simulated local response."


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! Type a message and I will reply locally without using any external API."
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    assistant_response = generate_mock_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response
    })

    with st.chat_message("assistant"):
        st.markdown(assistant_response)

        