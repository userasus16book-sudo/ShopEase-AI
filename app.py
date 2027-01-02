
import streamlit as st
from services.ai_engine import get_ai_response


# ==========================================
# ShopEase AI - Customer Support Chatbot
# ==========================================

st.set_page_config(
    page_title="ShopEase AI",
    page_icon="🛍️",
    layout="centered"
)


# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

.main-title {
    text-align: center;
    color: #2563EB;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748B;
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<div class="main-title">🛍️ ShopEase AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Intelligent Shopping Assistant</div>',
    unsafe_allow_html=True
)

st.divider()


# Sidebar
with st.sidebar:
    st.title("🛍️ ShopEase AI")
    st.write("Customer Support Assistant")

    st.divider()

    st.subheader("Our Services")

    st.write("📦 Order Support")
    st.write("💳 Payment Support")
    st.write("🔄 Returns & Refunds")
    st.write("🛒 Product Information")
    st.write("🚚 Shipping Support")

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! Welcome to ShopEase. "
                    "How can I help you today?"
                )
            }
        ]
        st.rerun()


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! Welcome to ShopEase! 👋 "
                "I'm your AI shopping assistant. "
                "You can ask me about orders, payments, "
                "products, shipping, returns and refunds."
            )
        }
    ]


# Display previous messages


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":
            st.markdown(
                f"<div style='color: #1E3A8A; font-weight: 500;'>"
                f"{message['content']}"
                f"</div>",
                unsafe_allow_html=True
            )
        else:
            st.write(message["content"])




# Chat input
user_input = st.chat_input(
    "Ask me about orders, payments, products or refunds..."
)


# Generate AI response
if user_input:

    # Display customer message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("ShopEase AI is thinking..."):

            chat_history = st.session_state.messages[:-1]

            ai_response = get_ai_response(
                user_input,
                chat_history
            )

            st.write(ai_response)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })
