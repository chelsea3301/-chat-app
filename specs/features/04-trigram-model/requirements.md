Feature 4: Trigram Model

Purpose

This feature allows the chatbot to generate responses using either a bigram or trigram language model. It uses groups of consecutive words from the training corpus to predict the next word.

Functional Requirements

1. The program must load text from the existing training corpus.
2. It must build a bigram model using pairs of consecutive words.
3. It must build a trigram model using groups of three consecutive words.
4. The program must allow the user to choose between the bigram and trigram models.
5. The trigram model must use two consecutive words to predict the next word.
6. If a trigram sequence has no possible next word, the program must fall back to the bigram model at that step.
7. The program must use random selection when multiple next words are available.
8. It must generate chatbot responses using the selected model.
9. It must display the number of keys in both the bigram and trigram models.
10. It must handle missing or empty training files without crashing.

Technical Requirements

1. Use Python 3.10 or later.
2. Use dictionaries to store the bigram and trigram models.
3. Use tuples to represent groups of consecutive words.
4. Use functions to organise the implementation.
5. Use Python’s standard library only.

Expected Outcome

The chatbot should allow users to select either a bigram or trigram model, generate short responses using the selected model, fall back to the bigram model when a trigram sequence cannot continue, and display the number of keys in both models.