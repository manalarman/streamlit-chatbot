import streamlit as st

# Page configuration
st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="centered"
)

# Sidebar
with st.sidebar:
    st.title("🤖 AI Chat Assistant")

    st.markdown("""
    This is a simple ChatGPT-like application built with Streamlit.

    Features:
    - Chat interface
    - Mock AI responses
    - Session chat history
    """)

    # Clear chat button
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Main title
st.title("💬 AI Chat Assistant")

st.markdown(
    "A simple chatbot built using Streamlit with locally generated responses."
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🤖"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

# Mock AI response function
def generate_response(user_message):

    user_message = user_message.lower()

    if "hello" in user_message or "hi" in user_message:
        return "Hello! 👋 Nice to meet you. How can I help you today?"

    elif "your name" in user_message:
        return "I'm an AI Chat Assistant built with Streamlit."

    elif "how are you" in user_message:
        return "I'm doing great! Thanks for asking 😊"

    elif "python" in user_message:
        return "Python is one of the most popular programming languages for AI and data science."

    elif "streamlit" in user_message:
        return "Streamlit is an amazing Python framework for building interactive web apps quickly."

    elif "bye" in user_message:
        return "Goodbye 👋 Have a wonderful day!"

    elif "thank" in user_message:
        return "You're welcome 😊"

    else:
        return (
            "That's interesting! "
            "This response is generated locally without using any external AI APIs."
        )

# Handle user message
if user_input:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Generate response
    response = generate_response(user_input)

    # Store assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Display assistant response
    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(response)