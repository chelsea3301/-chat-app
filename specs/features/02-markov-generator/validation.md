Feature 2: Markov Text Generator

Testing Checklist

1. Confirm that the program can open and read the training text file.
2. Confirm that the text is correctly split into individual words.
3. Check that the dictionary stores words and their possible next words.
4. Confirm that the generator can produce text using the stored word patterns.
5. Check that generated text does not exceed the set word limit.
6. Test the program with an empty training file.
7. Test the program when the training file is missing.

Expected Results

* The program should read the training corpus successfully.
* The dictionary should contain word patterns from the corpus.
* The generator should produce text based on those patterns.
* The program should handle missing or empty files without crashing.