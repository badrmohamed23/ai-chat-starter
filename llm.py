import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain.messages import SystemMessage, HumanMessage, AIMessage
from datetime import datetime

# ============================================
# SETUP
# ============================================

load_dotenv()
YOUR_API_KEY = os.getenv("api_key")

# Debug: confirm key loaded (remove after testing)
print(f"DEBUG: Key loaded? {YOUR_API_KEY is not None}")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=YOUR_API_KEY,
    temperature=0.7,
    max_tokens=2000,
    timeout=30
)

print("\nWelcome to the chat with LLM.")
print("Type 'exit' to end the chat.\n")

start_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"Chat started at: {start_time}\n")

# Initialize history with system prompt
history = [SystemMessage(content="You are a helpful assistant.")]

# ============================================
# MAIN CHAT LOOP (single loop only)
# ============================================

while True:
    # ---- GET USER INPUT ----
    user_input = input("You: ")
    timestamp = datetime.now().strftime("%H:%M:%S")

    # ---- EXIT CHECK ----
    if user_input.lower() == 'exit':
        print("Exiting the chat. Goodbye!")
        break

    # ---- EMPTY INPUT GUARD ----
    if not user_input.strip():
        continue

    # ---- PRINT USER MESSAGE ----
    print(f"[{timestamp}] You: {user_input}")

    # ---- ADD TO HISTORY ----
    history.append(HumanMessage(content=user_input))

    # ---- CALL LLM ----
    print(f"[{timestamp}] LLM: ", end="", flush=True)

    try:
        response = llm.invoke(history)
        ai_text = response.content
        print(ai_text)

        # ---- ADD AI RESPONSE TO HISTORY (once, with actual text) ----
        history.append(AIMessage(content=ai_text))

    except Exception as e:
        print(f"\n[ERROR: {e}]")
        continue

    print()  # blank line between turns