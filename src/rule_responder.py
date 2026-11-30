# CS 212 Final Project: Chat App
# Feature 1: Rule Responder
# Development assistance: ChatGPT (OpenAI)
# Language: Python 3.10+

import re

RULES = {
    r"\b(hi|hello|hey)\b": "Hello! How can I help you today?",
    r"\bgood morning\b": "Good morning! How are you?",
    r"\bgood afternoon\b": "Good afternoon! How can I help?",
    r"\bhow are you\b": "I'm doing well, thanks for asking!",
    r"\bwhat is your name\b": "I'm your chat assistant!",
    r"\bwho created you\b": "I was created as a CS 212 project.",
    r"\b(thank you|thanks)\b": "You're welcome!",
    r"\b(help|assist)\b": "Sure! What do you need help with?",
    r"\b(bye|goodbye)\b": "Goodbye! Have a great day!"
}


def get_response(message):
    message = message.strip()

    if not message:
        return "Say something and I will reply."

    for pattern, response in RULES.items():
        if re.search(pattern, message, re.IGNORECASE):
            return response

    name_match = re.search(
        r"\bmy name is ([A-Za-z]+)\b",
        message,
        re.IGNORECASE
    )

    if name_match:
        name = name_match.group(1)
        return f"Nice to meet you, {name}!"

    return "I'm not sure how to respond to that. Can you say it differently?"


def main():
    print("Chatbot: Hello! Welcome to my chat app.")
    print("Type 'bye' to end the conversation.")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print("Chatbot:", response)

        if re.search(r"\b(bye|goodbye)\b", user_input, re.IGNORECASE):
            break


if __name__ == "__main__":
    main()