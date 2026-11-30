# CS 212 Final Project: Chat App
# Feature 5: Spell Checker
# Development assistance: ChatGPT (OpenAI GPT-6)
# Editor: TextEdit
# Language: Python 3.10+

import re
import difflib
from pathlib import Path


WORD_LIST_FILE = Path(__file__).resolve().parent.parent / "data" / "words.txt"


def load_word_list():
    try:
        text = WORD_LIST_FILE.read_text(encoding="utf-8")

    except OSError:
        print("Error: Word list file not found or cannot be opened.")
        return None

    if not text.strip():
        print("Error: Word list file is empty.")
        return None

    words = set()

    for line in text.splitlines():
        word = line.strip().lower()

        if word:
            words.add(word)

    return words


def check_spelling(message, word_list):
    message_words = re.findall(r"[a-zA-Z]+(?:'[a-zA-Z]+)?", message.lower())

    misspelled_words = {}

    for word in message_words:
        if word not in word_list:
            if word not in misspelled_words:
                suggestions = difflib.get_close_matches(
                    word,
                    sorted(word_list),
                    n=1,
                    cutoff=0.6
                )

                if suggestions:
                    misspelled_words[word] = suggestions[0]
                else:
                    misspelled_words[word] = None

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
        print("\nPossible spelling mistakes:")

        for word, suggestion in misspelled_words.items():
            if suggestion:
                print(f"{word} -> Suggested correction: {suggestion}")
            else:
                print(f"{word} -> No close suggestion found.")

    else:
        print("No possible spelling mistakes found.")


if __name__ == "__main__":
    main()