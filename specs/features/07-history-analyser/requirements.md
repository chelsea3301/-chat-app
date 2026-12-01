# Feature 7: Conversation History Analyser

## Purpose

The program should analyse saved conversation history and provide statistics about the words used by the user.

## Requirements

1. The program must load saved conversation transcripts from the `history/` folder.
2. It must allow the user to select a saved conversation by filename or from a numbered list.
3. It must analyse messages written by the user only, ignoring chatbot responses.
4. It must count the frequency of words used by the user.
5. It must display the ten most frequently used words and their counts.
6. It may use an optional stopwords file stored in `data/stopwords.txt` to ignore common words.
7. It must handle missing or empty history files without crashing.
8. It must handle cases where there are no user messages to analyse.