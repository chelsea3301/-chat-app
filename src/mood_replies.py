# CS 212 Final Project: Chat App
# Feature 6: Mood-Based Reply Selection
# Development assistance: ChatGPT (OpenAI)
# Editor: TextEdit
# Language: Python 3.10+

import random

MOOD_KEYWORDS = {
    "happy": ["happy", "excited", "great", "joy", "wonderful", "amazing"],
    "sad": ["sad", "depressed", "lonely", "upset", "unhappy", "cry"],
    "angry": ["angry", "mad", "annoyed", "furious", "irritated"]
}

MOOD_RESPONSES = {
    "happy": [
        "That's wonderful! I'm glad you're feeling good.",
        "Your happiness is contagious!",
        "That's great to hear! Keep enjoying your day."
    ],
    "sad": [
        "I'm sorry you're feeling this way. I'm here to listen.",
        "It's okay to have difficult days. Be kind to yourself.",
        "I hope things get better for you soon."
    ],
    "angry": [
        "That sounds frustrating. Take a moment to breathe.",
        "I understand that you're upset. Try to take things one step at a time.",
        "It's okay to feel angry. Give yourself some time to calm down."
    ],
    "neutral": [
        "Tell me more.",
        "I'm listening. What else is on your mind?",
        "How can I help you today?"
    ]
}

def detect_mood(message):
    message = message.lower()

    for mood, keywords in MOOD_KEYWORDS.items():
        for keyword in keywords:
            if keyword in message:
                return mood

    return "neutral"

def select_reply(mood):
    responses = MOOD_RESPONSES.get(mood, MOOD_RESPONSES["neutral"])
    return random.choice(responses)

def main():
    print("Mood-Based Chatbot")
    print("------------------")

    message = input("Enter a message: ")

    if not message.strip():
        print("You entered an empty message.")
        return

    mood = detect_mood(message)
    reply = select_reply(mood)

    print(f"Detected mood: {mood}")
    print(f"Chatbot: {reply}")

if __name__ == "__main__":
    main()