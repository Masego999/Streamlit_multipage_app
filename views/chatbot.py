import time
import random
import streamlit as st

# Streamlit chatbot emulator
st.title("Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is up?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    def response_generator():
        response = random.choice(
            [
                "Hey I need help with SQL",
                "Hey is this a free website",
                "Hey just checking up on you",
                "Wassup do you have a youtube yet"
            ]
        )
        for word in response.split():
            yield word + " "
            time.sleep(0.05)

    # Display assistant response word by word
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""
        for word in response_generator():
            full_response += word
            placeholder.markdown(full_response)

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})