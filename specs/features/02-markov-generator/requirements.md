Feature 2: Markov Text Generator

Purpose

The Markov Text Generator allows the chatbot to generate simple text by learning word patterns from a training corpus.

Functional Requirements

1. The program must read training text from a plain .txt file.
2. It must convert the text to lowercase and remove punctuation from words.
3. It must split the cleaned text into individual words.
4. It must build a successor map using tuples of two consecutive words as dictionary keys.
5. Each key must store a list of possible words that follow that pair.
6. The generator must use the successor map to produce new text.
7. It should attempt to start generation using a pair of consecutive words found in the user’s message.
8. If no suitable starting pair is found, it must choose a random starting pair from the training corpus.
9. The default generated text length must be 15 words, stored in a named constant.
10. The program must accept an optional random seed for reproducible output.
11. The program must handle missing, empty or insufficient training files without crashing.

Technical Requirements

1. Use Python 3.10 or later.
2. Use dictionaries, lists and tuples to store and process words.
3. Use Python’s random module for text generation.
4. Use only Python’s standard library.
5. Store the training corpus in a plain text file.
6. Document the corpus title, author and source in data/SOURCES.md.

Expected Outcome

The generator should produce simple text based on patterns learned from the training corpus. It should use pairs of words to determine possible next words and support reproducible output when a random seed is provided.