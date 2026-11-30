# CS 212 Final Project: Chat App
# Feature 7: Conversation History Analyser
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import json
import re
from collections import Counter
from pathlib import Path

HISTORY_FILE = Path(__file__).resolve().parent.parent / "data" / "conversation_history.json"


def load_history():
    try:
        text = HISTORY_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Error: Conversation history file not found.")
        return None
    except OSError:
        print("Error: Unable to read conversation history.")
        return None

    if not text.strip():
        print("Error: Conversation history file is empty.")
        return None

    try:
        history = json.loads(text)
    except json.JSONDecodeError:
        print("Error: Conversation history file contains invalid data.")
        return None

    return history


def analyse_history(history):
    total_messages = len(history)
    user_messages = 0
    chatbot_messages = 0
    word_counts = Counter()

    for entry in history:
        role = entry.get("role", "")
        message = entry.get("message", "")

        if role.lower() in ["you", "user"]:
            user_messages += 1
        elif role.lower() == "chatbot":
            chatbot_messages += 1

        words = re.findall(r"[a-zA-Z']+", message.lower())
        word_counts.update(words)

    return total_messages, user_messages, chatbot_messages, word_counts


def main():
    history = load_history()

    if history is None:
        return

    if not history:
        print("No conversation history to analyse.")
        return

    total, user_count, chatbot_count, word_counts = analyse_history(history)

    print("Conversation History Analysis")
    print("-----------------------------")
    print(f"Total messages: {total}")
    print(f"User messages: {user_count}")
    print(f"Chatbot messages: {chatbot_count}")

    print("\nMost frequently used words:")

    for word, count in word_counts.most_common(5):
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()