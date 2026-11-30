Feature 5: Spell Checker – Validation

Test Cases

1. Normal Operation: Confirm that the program checks words in a user’s message.
2. Correct Words: Confirm that correctly spelled words are recognized and not reported as errors.
3. Misspelled Words: Confirm that words not found in the dictionary are identified.
4. Spelling Suggestions: Confirm that the program suggests the closest correct spelling using difflib.
5. No Close Match: Confirm that the program handles words without a suitable spelling suggestion.
6. Case Handling: Confirm that uppercase and lowercase words are checked correctly.
7. Missing File: Confirm that an error message appears when data/words.txt is missing.
8. Empty File: Confirm that an error message appears when the word-list file is empty.
9. Dictionary Lookup: Confirm that dictionary words are stored in a set and checked correctly.

Expected Result

The program should identify possible spelling mistakes, suggest the closest corrections where available, recognize correctly spelled words, and handle missing or empty word-list files without crashing.