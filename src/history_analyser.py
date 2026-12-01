# CS 212 Final Project: Chat App
# Feature 7: Conversation History Analyser
# Development assistance: ChatGPT (OpenAI GPT-6)
# Editor: TextEdit
# Language: Python 3.10+

import re
from collections import Counter
from pathlib import Path


HISTORY_FOLDER = Path(__file__).resolve().parent.parent / "history"
STOPWORDS_FILE = Path(__file__).resolve().parent.parent / "data" / "stopwords.txt"


def list_history_files():
    if not HISTORY_FOLDER.exists():
        print("Error: History folder not found.")
        return []

    files = sorted(HISTORY_FOLDER.glob("*.txt"))

    if not files:
        print("No saved conversation files found.")
        return []

    print("\nAvailable conversation files:")

    for number, file in enumerate(files, start=1):
        print(f"{number}. {file.name}")

    return files


def select_history_file(files):
    selection = input("\nEnter the filename or number of the conversation: ").strip()

    if selection.isdigit():
        number = int(selection)

        if 1 <= number <= len(files):
            return files[number - 1]

    else:
        for file in files:
            if selection == file.name:
                return file

    print("Error: Invalid conversation selection.")
    return None


def load_stopwords():
    if not STOPWORDS_FILE.exists():
        return set()

    try:
        text = STOPWORDS_FILE.read_text(encoding="utf-8")
        return set(text.lower().split())

    except OSError:
        print("Warning: Could not load stopwords.")
        return set()


def analyse_history(file_path):
    try:
        text = file_path.read_text(encoding="utf-8")

    except OSError:
        print("Error: Unable to read the selected conversation.")
        return None

    if not text.strip():
        print("Error: The selected conversation file is empty.")
        return None

    user_messages = []

    for line in text.splitlines():
        if line.startswith("user:"):
            message = line.split(":", 1)[1].strip()
            user_messages.append(message)

    if not user_messages:
        print("No user messages found to analyse.")
        return None

    stopwords = load_stopwords()
    word_counts = Counter()

    for message in user_messages:
        words = re.findall(r"[a-zA-Z']+", message.lower())

        for word in words:
            if word not in stopwords:
                word_counts[word] += 1

    return len(user_messages), word_counts


def main():
    print("Conversation History Analyser")
    print("-----------------------------")

    files = list_history_files()

    if not files:
        return

    selected_file = select_history_file(files)

    if selected_file is None:
        return

    result = analyse_history(selected_file)

    if result is None:
        return

    user_count, word_counts = result

    print("\nConversation Analysis")
    print("---------------------")
    print(f"Selected file: {selected_file.name}")
    print(f"User messages analysed: {user_count}")

    if not word_counts:
        print("No words found to analyse.")
        return

    print("\nTen most frequently used words:")

    for word, count in word_counts.most_common(10):
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()