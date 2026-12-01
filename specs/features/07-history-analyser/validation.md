# Feature 7: Conversation History Analyser Validation

The feature will be tested using the following cases:

1. Confirm that the program lists available conversation transcripts in the `history/` folder.
2. Confirm that a transcript can be selected by filename.
3. Confirm that a transcript can be selected using its list number.
4. Check that only messages written by the user are analysed.
5. Confirm that chatbot messages are excluded from the analysis.
6. Check that word frequencies are counted correctly.
7. Confirm that the ten most frequently used words are displayed with their counts.
8. Test that common words are excluded when a stopwords file is used.
9. Test the program when the history folder or selected file is missing.
10. Test the program when the selected history file is empty.
11. Confirm that the program handles conversations without user messages without crashing.