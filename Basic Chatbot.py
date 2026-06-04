from datetime import datetime

import pyjokes
import pyjokes


def chatbot():
    print("🤖 Smart Chatbot")
    print("Type 'help' to see commands.")
    print("Type 'bye' to exit.\n")

    name = ""

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hello! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm doing great. Thanks for asking!")

        elif user_input.startswith("my name is"):
            name = user_input.replace("my name is", "").strip().title()
            print(f"Bot: Nice to meet you, {name}!")

        elif user_input == "what is my name":
            if name:
                print(f"Bot: Your name is {name}.")
            else:
                print("Bot: I don't know your name yet. Tell me using 'My name is ...'")

        elif user_input == "time":
            current_time = datetime.now().strftime("%H:%M:%S")
            print("Bot: Current time is", current_time)

        elif user_input == "joke":
            joke = pyjokes.get_joke()
            print(joke)

        elif user_input == "thanks":
            print("Bot: You're welcome!")

        elif user_input == "help":
            print("""
Available Commands:
- hello / hi / hey
- how are you
- my name is <name>
- what is my name
- time
- joke
- thanks
- bye
            """)

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()