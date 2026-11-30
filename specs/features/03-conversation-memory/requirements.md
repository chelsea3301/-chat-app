Feature 3: Conversation Memory and Saved History

Purpose

This feature allows the chatbot to remember messages exchanged during a conversation and save them for future reference.

Functional Requirements

1. The program must use a class called ChatSession to manage conversations.
2. It must store conversation turns in a list.
3. Each turn must identify the speaker as either user or bot.
4. Every user message and chatbot response must be added to the conversation history.
5. The chatbot must remember the user’s name when provided.
6. The program must provide a save(path) method to save conversation history to a plain text file.
7. Each saved turn must appear on a separate line using the format user: hello or bot: Hello!.
8. The program must provide a load(path) method to retrieve previously saved conversations.
9. When the user types bye, the conversation must be saved automatically in the history/ folder using a timestamped filename.
10. The program must handle missing, empty or invalid history files without crashing.

Technical Requirements

1. Use Python 3.10 or later.
2. Use classes and objects to manage conversation data.
3. Use a list to store conversation turns.
4. Use file handling to save and load text files.
5. Use timestamps to create unique conversation filenames.
6. Use only Python’s standard library.

Expected Outcome

The chatbot should remember messages exchanged during a session, remember the user’s name, save conversations in readable text files and retrieve previously saved conversations when requested.