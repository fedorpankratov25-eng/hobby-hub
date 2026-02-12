import streamlit as st

st.set_page_config(page_title="Hobby Hub Chatbot", page_icon="💬")

st.title("💬  chaty boty bestie")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your message...")

def bot_reply(user_text):
    user_text = user_text.lower()

    if "hello" in user_text or "hi" in user_text:
        return "Hello! What hobby are you interested in?"
    elif "gaming" in user_text:
        return "Nice! What kind of games do you like?"
    elif "music" in user_text:
        return "Music is awesome 🎵 Do you play an instrument?"
    elif "bye" in user_text:
        return "Goodbye! Come back anytime 😊"
    else:
        return "Sorry, I don't understand yet. Try asking about hobbies!"

if user_input:
    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Generate bot response
    response = bot_reply(user_input)

    # Save bot message
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
