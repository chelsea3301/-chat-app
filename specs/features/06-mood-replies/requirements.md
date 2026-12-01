# Feature 6: Mood-Based Reply Selection

## Purpose

The chatbot should analyse the mood expressed in a user's message by calculating a mood score and selecting a suitable response.

## Requirements

1. The program must contain a list or set of positive words and a list or set of negative words.
2. It must count the positive and negative words found in a user's message.
3. It must calculate the mood score by subtracting the number of negative words from the number of positive words.
4. A positive score must produce an upbeat response.
5. A negative score must produce a calm and supportive response.
6. A score of zero must produce a neutral response.
7. The program must handle words that appear in both the positive and negative word lists.
8. The program must handle empty messages without crashing.