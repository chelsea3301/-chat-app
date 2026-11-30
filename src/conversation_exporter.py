# CS 212 Final Project: Chat App
# Feature 8: Conversation Exporter (Extra Credit)
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import json
from pathlib import Path

HISTORY_FILE = Path(__file__).resolve().parent.parent / "data" / "conversation_history.json"
EXPORT_FILE = Path(__file__).resolve().parent.parent / "data" / "conversation_export.txt"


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


def export_history(history):
    if not history:
        print("No conversation history to export.")
        return

    try:
        with open(EXPORT_FILE, "w", encoding="utf-8") as file:
            for entry in history:
                role = entry.get("role", "Unknown")
                message = entry.get("message", "")

                file.write(f"{role}: {message}\n")

        print("Conversation history exported successfully.")
        print(f"Export location: {EXPORT_FILE}")

    except OSError:
        print("Error: Unable to create or write to export file.")


def main():
    history = load_history()

    if history is None:
        return

    export_history(history)


if __name__ == "__main__":
    main()