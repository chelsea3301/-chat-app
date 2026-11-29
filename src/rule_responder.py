# CS 212 Final Project: Chat App
# Feature 1: Rule Responder
# Development assistance: ChatGPT (OpenAI)
# Editor: Antigravity
# Language: Python 3.10+

import re

RULES = {
    r"\b(hi|hello|hey)\b": "Hello! How can I help you today?",
    r"\bhow are you\b": "I'm doing well, thanks for asking! How are you?",
    r"\bwhat is your name\b": "I'm your chat assistant!",
    r"\b(thank you|thanks)\b": "You're welcome!",
    r"\b(bye|goodbye)\b": "Goodbye! Have a great day!"
}


def get_response(message):
    message = message.lower().strip()

    for pattern, response in RULES.items():
        if re.search(pattern, message):
            return response

    return "I'm not sure how to respond to that. Can you say it differently?"


def main():
    print("Chatbot: Hello! Welcome to my chat app.")
    print("Type 'exit' to end the conversation.")

    while True:
        user_input = input("You: ")

        if user_input.lower().strip() == "exit":
            print("Chatbot: Goodbye!")
            break

        if not user_input.strip():
            print("Chatbot: Please enter a message.")
            continue

        response = get_response(user_input)
        print("Chatbot:", response)


if __name__ == "__main__":
    main()