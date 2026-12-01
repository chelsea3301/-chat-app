# CS 212 Final Project: Chat App
# Feature 6: Mood-Based Reply Selection
# Development assistance: ChatGPT (OpenAI GPT-6)
# Editor: TextEdit
# Language: Python 3.10+

import random

POSITIVE_WORDS = {
    "happy", "excited", "great", "joy", "wonderful",
    "amazing", "good", "love", "excellent", "awesome",
    "hopeful", "glad", "fantastic", "beautiful", "enjoy"
}

NEGATIVE_WORDS = {
    "sad", "depressed", "lonely", "upset", "unhappy",
    "cry", "angry", "mad", "annoyed", "furious",
    "irritated", "bad", "hate", "terrible", "awful"
}

MOOD_RESPONSES = {
    "positive": [
        "That's wonderful! I'm glad you're feeling good.",
        "Your positive energy is contagious!",
        "That's great to hear! Keep enjoying your day."
    ],
    "negative": [
        "I'm sorry you're feeling this way. I'm here to listen.",
        "It's okay to have difficult days. Be kind to yourself.",
        "I hope things get better for you soon."
    ],
    "neutral": [
        "Tell me more.",
        "I'm listening. What else is on your mind?",
        "How can I help you today?"
    ]
}


def calculate_mood_score(message):
    words = message.lower().split()

    positive_count = sum(1 for word in words if word.strip(".,!?;:") in POSITIVE_WORDS)
    negative_count = sum(1 for word in words if word.strip(".,!?;:") in NEGATIVE_WORDS)

    return positive_count - negative_count


def select_reply(score):
    if score > 0:
        mood = "positive"
    elif score < 0:
        mood = "negative"
    else:
        mood = "neutral"

    reply = random.choice(MOOD_RESPONSES[mood])

    return mood, reply


def main():
    print("Mood-Based Chatbot")
    print("------------------")

    message = input("Enter a message: ")

    if not message.strip():
        print("You entered an empty message.")
        return

    score = calculate_mood_score(message)
    mood, reply = select_reply(score)

    print(f"Mood score: {score}")
    print(f"Detected mood: {mood}")
    print(f"Chatbot: {reply}")


if __name__ == "__main__":
    main()