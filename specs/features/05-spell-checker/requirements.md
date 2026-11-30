Feature 5: Spell Checker

Purpose

The spell checker will identify words in a user’s message that may be misspelled by comparing them with a word list and suggesting the closest correct spelling.

Requirements

1. The program must load a word list from data/words.txt.
2. The word list must contain one word per line.
3. It must separate a user’s message into individual words.
4. It must convert words to lowercase before checking them.
5. It must use a set to store the dictionary words for efficient lookup.
6. It must identify words that are not found in the word list.
7. It must suggest the closest correct spelling for each misspelled word using Python’s difflib module.
8. It must display the original misspelled word and its suggested correction.
9. It must handle missing or empty word-list files.
10. It must use Python’s standard library only.
11. The code must be organized into functions and be easy to understand.

Expected Output

The program should identify misspelled words and display the closest suggested corrections. Words that are correctly spelled should not be reported as errors.