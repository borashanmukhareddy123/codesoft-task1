import re

responses = {
    "greeting": [
        "Hello! How can I help you today?",
        "Hi there! What would you like to talk about?",
        "Hey! I’m here to answer your questions."
    ],
    "farewell": [
        "Goodbye! Have a great day!",
        "See you later! Feel free to chat again anytime.",
        "Bye! Take care."
    ],
    "thanks": [
        "You’re welcome!",
        "No problem! Happy to help.",
        "Glad I could help!"
    ],
    "weather": [
        "It looks like a nice day to do something fun.",
        "I can’t see the weather, but I hope it’s pleasant where you are.",
        "Weather can change fast—remember to stay prepared!"
    ],
    "unknown": [
        "I’m not sure I understand. Can you try asking in a different way?",
        "That sounds interesting. Can you tell me more?",
        "I don’t have a good answer for that yet, but I’m learning!"
    ]
}

patterns = {
    "greeting": re.compile(r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b", re.I),
    "farewell": re.compile(r"\b(bye|goodbye|see you|talk later|farewell)\b", re.I),
    "thanks": re.compile(r"\b(thanks|thank you|thx|thankyou)\b", re.I),
    "weather": re.compile(r"\b(weather|rain|sunny|forecast|temperature)\b", re.I)
}


def match_intent(message: str) -> str:
    """Return the intent key for the user message."""
    for intent, pattern in patterns.items():
        if pattern.search(message):
            return intent
    return "unknown"


def get_response(intent: str) -> str:
    """Return a response string for the detected intent."""
    return responses[intent][0]


def main() -> None:
    print("Simple rule-based chatbot")
    print("Type 'quit' or 'exit' to stop.")
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            print("Bot: Please say something so I can respond.")
            continue

        if user_input.lower() in {"quit", "exit", "close", "stop"}:
            print("Bot: Goodbye!")
            break

        intent = match_intent(user_input)
        reply = get_response(intent)
        print(f"Bot: {reply}")


if __name__ == "__main__":
    main()
