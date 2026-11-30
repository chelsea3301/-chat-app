Feature 3: Conversation Memory and Saved History

Implementation Steps

1. Create a Python class called ChatSession to manage conversation history.
2. Use a list to store conversation turns.
3. Create a method to add user messages and chatbot responses using the speakers user and bot.
4. Add functionality to recognise and remember the user’s name.
5. Create a save(path) method to save conversation turns to a plain text file.
6. Format each saved turn on a separate line, using formats such as user: hello and bot: Hello!.
7. Create a load(path) method to retrieve previously saved conversations.
8. Create a method to display the conversation history.
9. Automatically save the conversation to a timestamped file in the history/ folder when the user types bye.
10. Handle missing, empty or invalid history files.
11. Test the feature by adding, saving, loading and displaying conversation turns.

Data Structures

* Classes: Manage conversation history and related operations.
* Objects: Represent individual chat sessions.
* Lists: Store conversation turns.
* Dictionaries: Represent individual turns with their speaker and message.

File Handling

The program will use Python’s file handling features to save and retrieve conversation history in plain text format. Timestamped filenames will help distinguish between saved conversations.

Expected Result

The chatbot should remember messages exchanged during a session, recognise the user’s name, save conversations as readable text files and retrieve previously saved conversations.