# CS 212 Final Project: Chat App
# Feature 4: Trigram Model
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import random
from pathlib import Path


CORPUS_FILE = Path(__file__).resolve().parent.parent / "data" / "chat_corpus.txt"


def build_trigram_map(words):
    successors = {}

    for index in range(len(words) - 2):
        word_pair = (words[index], words[index + 1])
        next_word = words[index + 2]

        if word_pair not in successors:
            successors[word_pair] = []

        successors[word_pair].append(next_word)

    return successors


def generate_text(successors, word_limit=15):
    if not successors:
        return ""

    current_pair = random.choice(list(successors.keys()))
    generated_words = [current_pair[0], current_pair[1]]

    for _ in range(word_limit - 2):
        possible_next_words = successors.get(current_pair)

        if not possible_next_words:
            break

        next_word = random.choice(possible_next_words)
        generated_words.append(next_word)

        current_pair = (current_pair[1], next_word)

    return " ".join(generated_words)


def main():
    try:
        text = CORPUS_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Error: Training file not found.")
        return

    if not text.strip():
        print("Error: Training file is empty.")
        return

    words = text.lower().split()

    if len(words) < 3:
        print("Error: Not enough words to build a trigram model.")
        return

    successors = build_trigram_map(words)

    print("Trigram Text Generator")
    print("----------------------")
    print("Generated text:")
    print(generate_text(successors))


if __name__ == "__main__":
    main()