
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq, APIConnectionError, APIStatusError, RateLimitError

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Page configuration
st.set_page_config(
    page_title="LLM AI Agent",
    page_icon="🤖",
    layout="centered"
)

# Initialize Groq client
if api_key:
    client = Groq(api_key=api_key)
else:
    client = None

# System instructions
SYSTEM_INSTRUCTIONS = (
    "You are a helpful educational AI assistant. "
    "Answer questions clearly and accurately. "
    "Use simple language and give examples when useful. "
    "If you are unsure, say so instead of inventing facts."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Application title
st.title("🤖 Simple LLM-Based AI Agent")

st.write(
    "Welcome! Ask me anything. "
    "I am powered by the Groq API."
)

st.divider()

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    st.success("Groq API Integration")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.info("Model: openai/gpt-oss-120b")

# Check API key
if not client:
    st.error(
        "API key not found. Please add GROQ_API_KEY "
        "to your .env file."
    )
    st.stop()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_query = st.chat_input("Type your question here...")

if user_query:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):
        st.markdown(user_query)

    # Generate AI response
    with st.chat_message("assistant"):

        try:
            with st.spinner("AI is thinking..."):

                messages = [
                    {
                        "role": "system",
                        "content": SYSTEM_INSTRUCTIONS
                    }
                ] + st.session_state.messages

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=messages,
                    temperature=0.7,
                    max_tokens=1024
                )

                answer = response.choices[0].message.content

                if not answer:
                    answer = "Sorry, no response was generated."

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

        except RateLimitError:
            st.error("API rate limit reached. Please try again later.")
            st.session_state.messages.pop()

        except APIConnectionError:
            st.error("Connection failed. Check your internet.")
            st.session_state.messages.pop()

        except APIStatusError as error:
            st.error(f"API error: {error.status_code}")
            st.session_state.messages.pop()

        except Exception as error:
            st.error(f"Unexpected error: {error}")
            st.session_state.messages.pop()
