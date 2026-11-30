# CS 212 Final Project: Chat App
# Feature 2: Markov Text Generator
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import random
import re
import argparse
from pathlib import Path


CORPUS_FILE = Path(__file__).resolve().parent.parent / "data" / "chat_corpus.txt"

DEFAULT_WORD_LIMIT = 15


def clean_words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def build_successor_map(words):
    successors = {}

    for i in range(len(words) - 2):
        bigram = (words[i], words[i + 1])
        next_word = words[i + 2]

        if bigram not in successors:
            successors[bigram] = []

        successors[bigram].append(next_word)

    return successors


def generate_text(
    successors,
    user_message="",
    word_limit=DEFAULT_WORD_LIMIT,
    seed=None
):
    if not successors or word_limit <= 0:
        return ""

    generator = random.Random(seed)

    user_words = clean_words(user_message)
    starting_bigram = None

    for i in range(len(user_words) - 1):
        possible_bigram = (user_words[i], user_words[i + 1])

        if possible_bigram in successors:
            starting_bigram = possible_bigram
            break

    if starting_bigram is None:
        starting_bigram = generator.choice(list(successors.keys()))

    generated_words = list(starting_bigram[:word_limit])

    while len(generated_words) < word_limit:
        current_bigram = tuple(generated_words[-2:])
        possible_next_words = successors.get(current_bigram)

        if not possible_next_words:
            break

        next_word = generator.choice(possible_next_words)
        generated_words.append(next_word)

    return " ".join(generated_words)


def main(seed=None):
    try:
        text = CORPUS_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Error: Training file not found.")
        return

    words = clean_words(text)

    if len(words) < 3:
        print("Error: Training file does not contain enough words.")
        return

    successors = build_successor_map(words)

    if not successors:
        print("Error: Could not build the bigram model.")
        return

    print("Markov Text Generator")
    print("---------------------")

    user_message = input("Enter a message to guide generation: ")

    print("\nGenerated text:")
    print(generate_text(successors, user_message, seed=seed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for reproducible output"
    )

    args = parser.parse_args()
    main(seed=args.seed)