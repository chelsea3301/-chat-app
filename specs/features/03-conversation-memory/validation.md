Feature 3: Conversation Memory and Saved History

Testing Checklist

1. Confirm that a ChatSession object can be created successfully.
2. Test adding user messages and chatbot responses to the conversation history.
3. Confirm that every turn identifies its speaker as either user or bot.
4. Confirm that multiple conversation turns are stored in the correct order.
5. Test whether the chatbot recognises and remembers a user’s name.
6. Test saving conversation history to a plain text file using save(path).
7. Confirm that each saved turn appears on a separate line in the correct format.
8. Test loading previously saved conversations using load(path).
9. Confirm that loaded messages match the saved messages.
10. Test automatic saving when the user types bye.
11. Confirm that automatic saving creates a timestamped file in the history/ folder.
12. Test the program when the history file does not exist.
13. Test the program when the history file is empty or contains invalid data.

Expected Results

* A ChatSession object should be created successfully.
* User and chatbot messages should be stored in the correct order.
* The chatbot should remember the user’s name when provided.
* Conversation history should be saved in readable plain text format.
* Previously saved messages should be loaded correctly.
* Typing bye should automatically save the conversation.
* Missing, empty or invalid files should be handled without crashing.