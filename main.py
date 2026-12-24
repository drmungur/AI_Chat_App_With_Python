"""Command-line entry point for AI Helper."""

import json
import os
from datetime import datetime

import ai_helper
import env_set_up

FILE_NAME = "conversation.json"


def save_to_file(message_list):
    """Persist a conversation as JSON without losing message metadata."""
    with open(FILE_NAME, "w", encoding="utf-8") as conversation_file:
        json.dump(message_list, conversation_file, indent=2, ensure_ascii=False)


def create_new_chat():
    print("New chat\n")
    print("Enter your message and press Return. Type 'quit' to finish.\n")
    message_list = []
    while True:
        user_message = input("You: ").strip()
        if user_message.lower() == "quit":
            break
        if not user_message:
            print("Please enter a message.")
            continue
        response = ai_helper.send_message(user_message)
        timestamp = datetime.now().isoformat(timespec="seconds")
        message_list.extend([
            {"time": timestamp, "author": "user", "content": user_message},
            {"time": timestamp, "author": "assistant", "content": response},
        ])
        print(f"ChatGPT: {response}")
    if message_list:
        save_to_file(message_list)
        print(f"Conversation saved to {FILE_NAME}.")
    print("Program ended.")


def load_latest_chat():
    """Display the most recently saved conversation, if one exists."""
    if not os.path.isfile(FILE_NAME):
        print("No saved conversation found.")
        return
    with open(FILE_NAME, "r", encoding="utf-8") as conversation_file:
        contents = conversation_file.read().strip()
    if not contents:
        print("The saved conversation is empty.")
        return
    try:
        messages = json.loads(contents)
    except json.JSONDecodeError:
        print(contents)  # Backward compatibility with old plain-text files.
        return
    for item in messages:
        author = item.get("author", "unknown").capitalize()
        timestamp = item.get("time", "")
        content = item.get("content", "")
        print(f"[{timestamp}] {author}: {content}")


def delete_chat():
    """Delete the saved conversation if it exists."""
    if os.path.isfile(FILE_NAME):
        os.remove(FILE_NAME)
        print("Conversation deleted.")
    else:
        print("No saved conversation to delete.")


def main():
    print("Welcome to AI Helper!")
    env_set_up.check_and_set_api_key()
    print("\nPress 1 for a new chat")
    print("Press 2 to load the latest chat")
    print("Press 3 to clear the saved chat")
    choice = input("User: ").strip()
    if choice == "1":
        create_new_chat()
    elif choice == "2":
        load_latest_chat()
    elif choice == "3":
        delete_chat()
    else:
        print("Invalid option. Choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
