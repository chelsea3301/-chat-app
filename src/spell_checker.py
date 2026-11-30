# CS 212 Final Project: Chat App
# Feature 5: Spell Checker
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import re
from pathlib import Path


WORD_LIST_FILE = Path(__file__).resolve().parent.parent / "data" / "word_list.txt"


def load_word_list():
    try:
        text = WORD_LIST_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Error: Word list file not found.")
        return None

    if not text.strip():
        print("Error: Word list file is empty.")
        return None

    words = set(text.lower().split())
    return words


def check_spelling(message, word_list):
    message_words = re.findall(r"[a-zA-Z']+", message.lower())
    misspelled_words = []

    for word in message_words:
        if word not in word_list and word not in misspelled_words:
            misspelled_words.append(word)

    return misspelled_words


def main():
    word_list = load_word_list()

    if word_list is None:
        return

    print("Spell Checker")
    print("-------------")

    message = input("Enter a message: ")

    misspelled_words = check_spelling(message, word_list)

    if misspelled_words:
        print("Possible spelling mistakes:")
        for word in misspelled_words:
            print(word)
    else:
        print("No possible spelling mistakes found.")


if __name__ == "__main__":
    main()