Feature 4: Trigram Model – Implementation Plan

Implementation Steps

1. Import the required Python standard library modules.
2. Load the existing training corpus from data/chat_corpus.txt.
3. Clean and split the training text into individual words.
4. Create a function that builds a bigram dictionary using two consecutive words as keys.
5. Create a function that builds a trigram dictionary using three consecutive words as keys.
6. Store possible next words in lists for both models.
7. Display the number of keys in the bigram and trigram dictionaries.
8. Allow the user to choose between the bigram and trigram models.
9. Create a function that generates text using the selected model and randomly selects possible next words.
10. If the trigram model cannot find a possible next word, use the bigram model as a fallback at that step.
11. Add error handling for missing or empty training files.
12. Display the generated chatbot response in the terminal.

Files

* src/trigram_model.py – contains the bigram and trigram model implementation.
* data/chat_corpus.txt – provides the training text.

Testing

The program will be tested with normal training text, both model choices, trigram fallback, missing training files and empty training files.