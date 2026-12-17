
import os
from dotenv import load_dotenv
from groq import Groq, APIConnectionError, APIStatusError, RateLimitError

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# Create Groq API client
client = Groq(api_key=api_key)

# Define AI assistant instructions
SYSTEM_INSTRUCTIONS = (
    "You are a helpful educational AI assistant. "
    "Answer user questions clearly and accurately. "
    "Use simple language and give examples when useful. "
    "If you are unsure, say so instead of inventing facts."
)

# Store conversation history
conversation = []

# Display welcome message
print("======================================")
print("       SIMPLE LLM-BASED AI AGENT")
print("======================================")
print("Powered by Groq API")
print("Type 'exit' to stop the conversation.")
print("======================================")

# Main conversation loop
while True:

    user_query = input("\nYou: ").strip()

    # Exit condition
    if user_query.lower() in ("exit", "quit", "bye"):
        print("Agent: Goodbye! Have a nice day.")
        break

    # Check empty input
    if not user_query:
        print("Agent: Please enter a question.")
        continue

    # Add user query to conversation
    conversation.append({
        "role": "user",
        "content": user_query
    })

    try:

        # Send messages to Groq API
        messages = [
            {
                "role": "system",
                "content": SYSTEM_INSTRUCTIONS
            }
        ] + conversation

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        # Get generated answer
        answer = response.choices[0].message.content

        if not answer:
            answer = "Sorry, I could not generate a response."

        # Display response
        print("\nAgent:", answer)

        # Store assistant response
        conversation.append({
            "role": "assistant",
            "content": answer
        })

        # Keep only recent 10 messages
        conversation = conversation[-10:]

    except RateLimitError:
        print("Agent: API rate limit reached. Please try again later.")
        conversation.pop()

    except APIConnectionError:
        print("Agent: Connection failed. Check your internet.")
        conversation.pop()

    except APIStatusError as error:
        print(f"Agent: API error. Status code: {error.status_code}")
        conversation.pop()

    except Exception as error:
        print("Agent: Unexpected error:", error)
        conversation.pop()
