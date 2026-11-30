Feature 2: Markov Text Generator

Implementation Steps

1. Create a plain text training corpus containing suitable sample sentences.
2. Read the training text from the file using Python file handling.
3. Convert the text to lowercase and remove punctuation.
4. Split the cleaned text into individual words.
5. Build a successor map using tuples of two consecutive words as dictionary keys.
6. Store possible next words in lists associated with each bigram.
7. Allow the generator to search for a starting bigram in the user’s message.
8. If no matching bigram is found, select a random bigram from the training corpus.
9. Generate text by randomly selecting possible next words.
10. Use a named constant to set the default output length to 15 words.
11. Allow an optional random seed to make generated results reproducible.
12. Test the generator using the training corpus and different starting messages.

Data Structures

* Lists: Store words and possible next words.
* Dictionaries: Store bigram keys and their possible successor words.
* Tuples: Represent pairs of consecutive words.

Error Handling

The program should check whether the training file exists, whether it contains text, and whether it has enough words to build a bigram model.

Expected Result

The generator should produce simple text based on patterns learned from the training corpus. It should use pairs of consecutive words to predict the next word and support reproducible results through an optional random seed.