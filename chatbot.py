# Basic Chatbot

def chatbot():
    print("===== WELCOME TO CHATBOT =====")
    print("Type 'bye' to exit")

    while True:
        user_input = input("\nYou: ").lower()

        if user_input == "hello":
            print("Bot: Hello! How are you?")

        elif user_input == "how are you":
            print("Bot: I am fine. Thank you!")

        elif user_input == "what is your name":
            print("Bot: I am a Python Chatbot.")

        elif user_input == "what can you do":
            print("Bot: I can answer simple questions.")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()