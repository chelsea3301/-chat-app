# Feature 7: Conversation History Analyser Plan

1. Import the required Python modules.
2. Locate saved conversation transcripts in the `history/` folder.
3. Display the available conversation files in a numbered list.
4. Allow the user to select a transcript by filename or number.
5. Read the selected transcript from the text file.
6. Extract messages written by the user only.
7. Convert the messages to lowercase and extract individual words.
8. Optionally load common words from `data/stopwords.txt` and exclude them.
9. Use a dictionary to count how often each word appears.
10. Sort the words by frequency and select the ten most common.
11. Display the ten most frequently used words and their counts.
12. Handle missing files, empty files and conversations without user messages.
13. Test the program using different saved conversation transcripts.