import re

print("🤖 Simple Chatbot")
print("Type 'bye' to exit.\n")

# Simple normalization: lowercase, strip spaces, remove punctuation
def normalize(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuation/emojis except spaces
    text = re.sub(r"\s+", " ", text)     # collapse extra spaces
    return text

# Map normalized inputs to responses
RESPONSES = {
    "hello": "Hi!",
    "hi": "Hello!",
    "hey": "Hey there!",
    "how are you": "I'm fine, thanks!",
    "how are you doing": "Doing well—appreciate you asking!",
    "whats up": "All good here. You?",
}

# Farewells that end the chat
FAREWELLS = {"bye", "goodbye", "see you", "quit", "exit"}

while True:
    raw = input("You: ")
    user = normalize(raw)

    # Exit if message contains a farewell phrase
    if any(user == fw or user.startswith(fw + " ") for fw in FAREWELLS):
        print("Bot: Goodbye!")
        break

    # Exact match response
    if user in RESPONSES:
        print(f"Bot: {RESPONSES[user]}")
        continue

    # Simple pattern-based replies
    if user.startswith("my name is "):
        name = user.replace("my name is ", "", 1).title()
        print(f"Bot: Nice to meet you, {name}!")
    elif user.startswith("what is your name") or user == "who are you":
        print("Bot: I'm a simple Python chatbot.")
    elif user.startswith("help"):
        print("Bot: Try greetings like 'hello', ask 'how are you', or say 'bye' to exit.")
    else:
        print("Bot: Sorry, I don't understand.")
