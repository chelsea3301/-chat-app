Feature 4: Trigram Model – Implementation Plan

Implementation Steps

1. Import the required Python modules.
2. Load the existing training corpus from the data folder.
3. Split the text into individual words.
4. Create a function that builds a trigram dictionary using pairs of consecutive words as keys.
5. Store possible next words in lists.
6. Create a function that generates text by randomly selecting possible next words.
7. Add error handling for missing or empty training files.
8. Display the generated text in the terminal.

Files

* src/trigram_model.py – contains the trigram model implementation.
* data/chat_corpus.txt – provides the training text.

Testing

The program will be tested with normal training text, a missing file, and an empty file.