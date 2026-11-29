Feature 2: Markov Text Generator

Purpose

The Markov Text Generator will allow the chatbot to generate simple responses by learning patterns from a text corpus.

Functional Requirements

1. The program must read text from a plain .txt training file.
2. It must split the text into individual words.
3. It must build a dictionary that stores each word and the words that follow it.
4. It must use the dictionary to generate new text based on learned word patterns.
5. The generated text must contain a reasonable number of words.
6. The program must handle an empty or missing training file without crashing.

Technical Requirements

1. Use Python 3.10 or later.
2. Use lists and dictionaries to store and process words.
3. Use tuples where appropriate to represent word sequences.
4. Use only Python’s standard library.
5. The training corpus must be in plain text format and must have its source documented in data/SOURCES.md.

Expected Outcome

The chatbot should be able to generate simple sentences using word patterns learned from the training text.