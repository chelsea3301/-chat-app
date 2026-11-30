# CS 212 Final Project: Chat App
# Feature 3: Conversation Memory and Saved History
# Development assistance: ChatGPT (OpenAI GPT-6)
# Editor: TextEdit
# Language: Python 3.10+

import re
from pathlib import Path
from datetime import datetime


HISTORY_DIR = Path(__file__).resolve().parent.parent / "history"


class ChatSession:

    def __init__(self):
        self.turns = []
        self.user_name = None

    def add_turn(self, speaker, message):
        if speaker not in ("user", "bot"):
            raise ValueError("Speaker must be 'user' or 'bot'.")

        entry = {
            "speaker": speaker,
            "message": message
        }

        self.turns.append(entry)

        if speaker == "user":
            match = re.search(
                r"my name is ([A-Za-z]+)",
                message,
                re.IGNORECASE
            )

            if match:
                self.user_name = match.group(1)

    def save(self, path):
        try:
            file_path = Path(path)
            file_path.parent.mkdir(parents=True, exist_ok=True)

            with open(file_path, "w", encoding="utf-8") as file:
                for turn in self.turns:
                    file.write(
                        f"{turn['speaker']}: {turn['message']}\n"
                    )

            print("Conversation history saved successfully.")
            return True

        except OSError:
            print("Error: Unable to save conversation history.")
            return False

    def load(self, path):
        try:
            file_path = Path(path)

            with open(file_path, "r", encoding="utf-8") as file:
                content = file.readlines()

            loaded_turns = []

            for line in content:
                line = line.rstrip("\n")

                if not line:
                    continue

                if ": " not in line:
                    print("Error: Invalid conversation history format.")
                    return False

                speaker, message = line.split(": ", 1)

                if speaker not in ("user", "bot"):
                    print("Error: Invalid speaker in history file.")
                    return False

                loaded_turns.append({
                    "speaker": speaker,
                    "message": message
                })

            self.turns = loaded_turns
            self.user_name = None

            for turn in self.turns:
                if turn["speaker"] == "user":
                    match = re.search(
                        r"my name is ([A-Za-z]+)",
                        turn["message"],
                        re.IGNORECASE
                    )

                    if match:
                        self.user_name = match.group(1)

            print("Conversation history loaded successfully.")
            return True

        except FileNotFoundError:
            print("No saved conversation history found.")
            return False

        except OSError:
            print("Error: Unable to load conversation history.")
            return False

    def display_history(self):
        if not self.turns:
            print("No conversation history to display.")
            return

        print("\nConversation History")
        print("--------------------")

        for turn in self.turns:
            print(f"{turn['speaker']}: {turn['message']}")


def main():
    session = ChatSession()

    print("Chatbot: Hello! Start chatting with me.")
    print("Chatbot: Type 'bye' to end the conversation.\n")

    while True:
        try:
            user_message = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChat ended.")
            break

        session.add_turn("user", user_message)

        if user_message.lower() == "bye":
            bot_reply = "Goodbye! Have a great day!"
            print(f"Chatbot: {bot_reply}")

            session.add_turn("bot", bot_reply)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.txt"

            session.save(HISTORY_DIR / filename)
            break

        elif not user_message:
            bot_reply = "Please enter a message."

        elif session.user_name and re.search(
            r"\bwhat is my name\b",
            user_message,
            re.IGNORECASE
        ):
            bot_reply = f"Your name is {session.user_name}."

        else:
            bot_reply = "I am here to chat with you!"

        print(f"Chatbot: {bot_reply}")
        session.add_turn("bot", bot_reply)


if __name__ == "__main__":
    main()