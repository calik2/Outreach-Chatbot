import streamlit as st
import random
import time

from chatbot import Chatbot

chatbot = Chatbot()

# Displays a message in the chat
st.write("Streamlit loves LLMs! 🤖 [Build your own chat app](https://docs.streamlit.io/develop/tutorials/llms/build-conversational-apps) in minutes, then make it powerful by adding images, dataframes, or even input widgets to the chat.")

# Also displays a message in the chat, but in small text
st.caption("Note that this demo app isn't actually connected to any LLMs. Those are expensive ;)")

# Initialize chat history, this is for displaying previous messages in Streamlit
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Let's start chatting! 👇"}]

# Display previous chat messages from history when the app starts up
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
INPUT_PROMPT = "What is up?"
chat_history = []
if prompt := st.chat_input(INPUT_PROMPT):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        # Add the user prompt to the chat context
        chat_history += [
            { "role": "user", "content": prompt }
        ]
        assistant_response = chatbot.get_response(chat_history)
        # TODO: DO I NEED ERROR HANDLING?
        assistant_text = assistant_response.output_text
        # Simulate stream of response with milliseconds delay
        full_response = ""
        for chunk in assistant_text.split():
            full_response += chunk + " "
            time.sleep(0.05)
            # Add a blinking cursor to simulate typing
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
    chat_history += assistant_response.output
