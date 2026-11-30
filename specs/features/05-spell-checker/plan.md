Feature 5: Spell Checker – Implementation Plan

Implementation Steps

1. Import the required Python modules, including difflib and pathlib.
2. Load the word list from data/words.txt.
3. Create a function to read and process the word list.
4. Convert all dictionary words to lowercase.
5. Store the dictionary words in a set for efficient lookup.
6. Create a function that separates a user’s message into individual words.
7. Check each word against the dictionary set.
8. Identify words that are not found in the dictionary.
9. Use difflib.get_close_matches() to find the closest spelling suggestion for each misspelled word.
10. Display each misspelled word and its suggested correction.
11. Add error handling for missing or empty word-list files.

Files

* src/spell_checker.py – contains the spell checker implementation.
* data/words.txt – contains the words used for checking, with one word per line.

Testing

The program will be tested with correctly spelled words, misspelled words with available suggestions, words without close matches, a missing word-list file, and an empty word-list file.