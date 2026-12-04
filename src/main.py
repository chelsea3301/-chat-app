# CS 212 Final Project: Chat App
# Student: Chelsea Aseda Adofo-Amoako
# Help received: ChatGPT (OpenAI GPT-6) for planning, specifications, code examples, debugging, and explanations.
# Tools used: TextEdit, Terminal, Python, Git, ChatGPT (GPT-6).
# Extension: Conversation Exporter.

import json
from datetime import datetime
from pathlib import Path

import rule_responder
import markov_generator
import trigram_model
import spell_checker
import mood_replies
import history_analyser
import conversation_exporter

from conversation_memory import ChatSession


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
HISTORY_DIR = ROOT_DIR / "history"

JSON_HISTORY_FILE = DATA_DIR / "conversation_history.json"


def load_training_models():
    try:
        text = markov_generator.CORPUS_FILE.read_text(encoding="utf-8")
    except OSError:
        print("Warning: Training corpus could not be loaded.")
        return {}, {}, {}

    words = markov_generator.clean_words(text)

    if len(words) < 4:
        print("Warning: Training corpus has too few words.")
        return {}, {}, {}

    bigram_model = markov_generator.build_successor_map(words)
    trigram_bigram = trigram_model.build_bigram_map(words)
    trigram_map = trigram_model.build_trigram_map(words)

    print(f"Bigram model keys: {len(bigram_model)}")
    print(f"Trigram model keys: {len(trigram_map)}")

    return bigram_model, trigram_bigram, trigram_map


def save_json_history(session):
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)

        if JSON_HISTORY_FILE.exists():
            text = JSON_HISTORY_FILE.read_text(encoding="utf-8")
            history = json.loads(text) if text.strip() else []
        else:
            history = []

        if not isinstance(history, list):
            history = []

        for turn in session.turns:
            history.append({
                "role": turn["speaker"],
                "message": turn["message"]
            })

        JSON_HISTORY_FILE.write_text(
            json.dumps(history, indent=4),
            encoding="utf-8"
        )

        print("JSON conversation history saved.")

    except (OSError, json.JSONDecodeError):
        print("Warning: Could not save JSON conversation history.")


def save_session(session):
    if not session.turns:
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"conversation_{timestamp}.txt"

    session.save(HISTORY_DIR / filename)
    save_json_history(session)


def check_user_spelling(message, word_list):
    if word_list is None:
        return "The spelling dictionary is unavailable."

    mistakes = spell_checker.check_spelling(message, word_list)

    if not mistakes:
        return "No possible spelling mistakes found."

    results = ["Possible spelling mistakes:"]

    for word, suggestion in mistakes.items():
        if suggestion:
            results.append(f"{word} -> {suggestion}")
        else:
            results.append(f"{word} -> No close suggestion found.")

    return "\n".join(results)


def analyse_saved_history():
    files = history_analyser.list_history_files()

    if not files:
        return

    selected_file = history_analyser.select_history_file(files)

    if selected_file is None:
        return

    result = history_analyser.analyse_history(selected_file)

    if result is None:
        return

    user_count, word_counts = result

    print("\nConversation Analysis")
    print("---------------------")
    print(f"User messages analysed: {user_count}")

    if not word_counts:
        print("No words found to analyse.")
        return

    print("\nTen most frequently used words:")

    for word, count in word_counts.most_common(10):
        print(f"{word}: {count}")


def generate_reply(message, selected_model, models):
    bigrams, trigram_bigrams, trigrams = models

    if selected_model == "bigram":
        return markov_generator.generate_text(
            bigrams,
            user_message=message
        )

    return trigram_model.generate_text(
        trigram_bigrams,
        trigrams,
        model="trigram"
    )


def get_chat_reply(message, selected_model, models):
    response = rule_responder.get_response(message)

    fallback = "I'm not sure how to respond to that. Can you say it differently?"

    if response != fallback:
        return response

    mood_score = mood_replies.calculate_mood_score(message)
    mood, mood_response = mood_replies.select_reply(mood_score)

    return mood_response


def main():
    session = ChatSession()

    models = load_training_models()
    word_list = spell_checker.load_word_list()
    selected_model = "bigram"

    print("\n================================")
    print("       WELCOME TO CHAT APP")
    print("================================")
    print("Type 'bye' to end the conversation.")
    print("Type '/help' to see available commands.\n")

    while True:
        try:
            user_message = input("You: ").strip()

        except (EOFError, KeyboardInterrupt):
            print("\nChat ended.")
            save_session(session)
            break

        session.add_turn("user", user_message)

        if user_message.lower() in ("bye", "goodbye"):
            bot_reply = rule_responder.get_response(user_message)
            print("Chatbot:", bot_reply)
            session.add_turn("bot", bot_reply)
            save_session(session)
            break

        elif user_message.lower() == "/help":
            bot_reply = (
                "Available commands:\n"
                "/spell <message> - Check spelling\n"
                "/history - Analyse saved conversations\n"
                "/export - Export conversations to a text file\n"
                "/model bigram - Select Bigram model\n"
                "/model trigram - Select Trigram model\n"
                "/generate <message> - Generate text using the selected model\n"
                "bye - End the conversation"
            )

        elif user_message.lower().startswith("/spell "):
            message_to_check = user_message[7:]
            bot_reply = check_user_spelling(
                message_to_check,
                word_list
            )

        elif user_message.lower() == "/history":
            analyse_saved_history()
            bot_reply = "History analysis completed."

        elif user_message.lower() == "/export":
            history = conversation_exporter.load_history()

            if history is not None:
                conversation_exporter.export_history(history)

            bot_reply = "Export command completed."

        elif (
            user_message.lower() == "/generate"
            or user_message.lower().startswith("/generate ")
        ):
            prompt = user_message[9:].strip()
            generated = generate_reply(
                prompt,
                selected_model,
                models
            )

            if generated:
                bot_reply = generated
            else:
                bot_reply = "Text generation is currently unavailable."

        elif user_message.lower() == "/model bigram":
            selected_model = "bigram"
            bot_reply = "Bigram model selected."

        elif user_message.lower() == "/model trigram":
            selected_model = "trigram"
            bot_reply = "Trigram model selected."

        elif user_message.lower().startswith("/model"):
            bot_reply = "Please enter /model bigram or /model trigram."

        elif (
            session.user_name
            and user_message.lower().strip("?!. ") == "what is my name"
        ):
            bot_reply = f"Your name is {session.user_name}."

        else:
            bot_reply = get_chat_reply(
                user_message,
                selected_model,
                models
            )

        print("Chatbot:", bot_reply)
        session.add_turn("bot", bot_reply)


if __name__ == "__main__":
    main()