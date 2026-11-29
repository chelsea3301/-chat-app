# CS 212 Final Project: Chat App
# Feature 2: Markov Text Generator
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import random
from pathlib import Path


CORPUS_FILE = Path(__file__).resolve().parent.parent / "data" / "chat_corpus.txt"


def build_successor_map(words):
    word_sequence = tuple(words)
    successors = {}

    for current_word, next_word in zip(word_sequence, word_sequence[1:]):
        if current_word not in successors:
            successors[current_word] = []

        successors[current_word].append(next_word)

    return successors


def generate_text(successors, word_limit=15):
    if not successors:
        return ""

    current_word = random.choice(list(successors.keys()))
    generated_words = [current_word]

    for _ in range(word_limit - 1):
        possible_next_words = successors.get(current_word)

        if not possible_next_words:
            break

        current_word = random.choice(possible_next_words)
        generated_words.append(current_word)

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

    if len(words) < 2:
        print("Error: Not enough words to generate text.")
        return

    successors = build_successor_map(words)

    print("Markov Text Generator")
    print("---------------------")
    print("Generated text:")
    print(generate_text(successors))


if __name__ == "__main__":
    main()