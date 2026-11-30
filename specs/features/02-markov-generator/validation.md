Feature 2: Markov Text Generator

Testing Checklist

1. Confirm that the program can open and read the plain text training corpus.
2. Confirm that the text is converted to lowercase and punctuation is removed.
3. Confirm that the cleaned text is correctly split into individual words.
4. Check that the successor map uses tuples of two consecutive words as dictionary keys.
5. Confirm that each bigram stores a list of possible next words.
6. Test whether the generator can start from a bigram found in the user’s message.
7. Confirm that a random starting bigram is selected when no matching pair is found.
8. Check that the default generated output contains no more than 15 words.
9. Test whether an optional random seed produces reproducible results.
10. Test the program with an empty training file.
11. Test the program when the training file is missing or contains too few words.

Expected Results

* The program should read and clean the training corpus successfully.
* The successor map should contain two-word tuple keys.
* Each key should have a list of possible next words.
* The generator should use a matching starting pair when available.
* The generator should select a random starting pair when no match is available.
* The default output should not exceed 15 words.
* The same random seed and inputs should produce reproducible results.
* The program should handle missing, empty or insufficient training files without crashing.