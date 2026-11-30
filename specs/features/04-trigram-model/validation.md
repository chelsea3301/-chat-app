# CS 212 Final Project: Chat App
# Feature 4: Trigram Model
# Development assistance: ChatGPT (OpenAI GPT-6)
# Editor: TextEdit
# Language: Python 3.10+

import random
import re
from pathlib import Path


CORPUS_FILE = Path(__file__).resolve().parent.parent / "data" / "chat_corpus.txt"
DEFAULT_WORD_LIMIT = 15


def clean_words(text):
    """Convert text into lowercase words without punctuation."""
    return re.findall(r"[a-z0-9']+", text.lower())


def build_bigram_map(words):
    """Build a dictionary using pairs of words as keys."""
    successors = {}

    for index in range(len(words) - 2):
        word_pair = (words[index], words[index + 1])
        next_word = words[index + 2]

        if word_pair not in successors:
            successors[word_pair] = []

        successors[word_pair].append(next_word)

    return successors


def build_trigram_map(words):
    """Build a dictionary using three consecutive words as keys."""
    successors = {}

    for index in range(len(words) - 3):
        word_group = (
            words[index],
            words[index + 1],
            words[index + 2]
        )

        next_word = words[index + 3]

        if word_group not in successors:
            successors[word_group] = []

        successors[word_group].append(next_word)

    return successors


def generate_text(bigrams, trigrams, model="trigram",
                  word_limit=DEFAULT_WORD_LIMIT, seed=None):

    rng = random.Random(seed)

    if model == "bigram":
        if not bigrams:
            return ""

        current_pair = rng.choice(list(bigrams.keys()))
        generated_words = list(current_pair)

    else:
        if not trigrams:
            return ""

        current_group = rng.choice(list(trigrams.keys()))
        generated_words = list(current_group)

    while len(generated_words) < word_limit:

        if model == "trigram":
            current_group = tuple(generated_words[-3:])
            possible_next_words = trigrams.get(current_group)

            if not possible_next_words:
                current_pair = tuple(generated_words[-2:])
                possible_next_words = bigrams.get(current_pair)

        else:
            current_pair = tuple(generated_words[-2:])
            possible_next_words = bigrams.get(current_pair)

        if not possible_next_words:
            break

        next_word = rng.choice(possible_next_words)
        generated_words.append(next_word)

    return " ".join(generated_words)


def main():
    try:
        text = CORPUS_FILE.read_text(encoding="utf-8")

    except OSError:
        print("Error: Unable to load the training file.")
        return

    if not text.strip():
        print("Error: Training file is empty.")
        return

    words = clean_words(text)

    if len(words) < 4:
        print("Error: Not enough words to build both models.")
        return

    bigrams = build_bigram_map(words)
    trigrams = build_trigram_map(words)

    print("Bigram and Trigram Text Generator")
    print("---------------------------------")
    print(f"Bigram model keys: {len(bigrams)}")
    print(f"Trigram model keys: {len(trigrams)}")

    print("\nChoose a language model:")
    print("1. Bigram")
    print("2. Trigram")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        selected_model = "bigram"
    elif choice == "2":
        selected_model = "trigram"
    else:
        print("Invalid choice. Please enter 1 or 2.")
        return

    generated_text = generate_text(
        bigrams,
        trigrams,
        model=selected_model
    )

    print("\nGenerated text:")
    print(generated_text)


if __name__ == "__main__":
    main()