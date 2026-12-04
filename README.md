CS 212 Final Project: Chat App

Project Description

This project is a simple chatbot developed using Python. It responds to user messages, generates text, remembers conversation details, checks spelling, detects mood and analyses saved conversations.

Features

1. Rule-Based Responder: Uses regular expressions to respond to greetings, questions, thanks and farewells.
2. Markov Text Generator: Generates text using a bigram model trained on a text corpus.
3. Conversation Memory: Stores conversation turns and remembers the user’s name.
4. Trigram Model: Generates text using bigram and trigram models.
5. Spell Checker: Identifies possible spelling mistakes and suggests corrections.
6. Mood-Based Replies: Detects positive and negative words and selects an appropriate response.
7. Conversation History Analyser: Analyses saved conversations and displays frequently used words.
8. Extension – Conversation Exporter: Exports saved conversation history into a readable text file.

Technologies Used

* Python 3
* Regular expressions
* JSON
* Git and Git branches
* Python standard library

How to Run the Application

1. Open Terminal.
2. Navigate to the project folder.
3. Run:

python3 src/main.py

Available Commands

* /help – Displays available commands.
* /spell <message> – Checks spelling.
* /history – Analyses saved conversations.
* /export – Exports conversation history.
* /model bigram – Selects the bigram model.
* /model trigram – Selects the trigram model.
* bye – Ends the conversation and saves the history.

Project Structure

* src/ – Contains the Python source code.
* data/ – Contains the training corpus and word list.
* specs/ – Contains feature requirements, plans and validation documents.
* history/ – Stores saved conversation transcripts.
* EXTENSIONS.md – Describes the project extension.

Author

Chelsea Aseda Adofo-Amoako

CS 212 Final Project