# CS 212 Final Project: Chat App
# Feature 3: Conversation Memory and Saved History
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import json
from pathlib import Path


HISTORY_FILE = Path(__file__).resolve().parent.parent / "data" / "conversation_history.json"


class ConversationMemory:

    def __init__(self):
        self.history = []

    def add_message(self, role, message):
        entry = {
            "role": role,
            "message": message
        }
        self.history.append(entry)

    def save_history(self):
        try:
            with open(HISTORY_FILE, "w", encoding="utf-8") as file:
                json.dump(self.history, file, indent=4)

            print("Conversation history saved successfully.")

        except OSError:
            print("Error: Unable to save conversation history.")

    def load_history(self):
        if not HISTORY_FILE.exists():
            print("No saved conversation history found.")
            return

        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                content = file.read()

                if not content.strip():
                    print("The conversation history file is empty.")
                    self.history = []
                    return

                self.history = json.loads(content)

            print("Conversation history loaded successfully.")

        except (OSError, json.JSONDecodeError):
            print("Error: Unable to load conversation history.")

    def display_history(self):
        if not self.history:
            print("No conversation history to display.")
            return

        print("\nConversation History")
        print("--------------------")

        for entry in self.history:
            print(f"{entry['role']}: {entry['message']}")


def main():
    memory = ConversationMemory()

    memory.add_message("You", "Hello!")
    memory.add_message("Chatbot", "Hello! How can I help you?")
    memory.add_message("You", "How are you?")
    memory.add_message("Chatbot", "I'm doing well, thanks for asking!")

    memory.save_history()

    memory.load_history()

    memory.display_history()


if __name__ == "__main__":
    main()