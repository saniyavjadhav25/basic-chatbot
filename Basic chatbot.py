# Enhanced Educational Chatbot

from datetime import datetime

print("==============================================")
print("      WELCOME TO EDUCATIONAL CHATBOT")
print("==============================================")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower()

    # Greetings
    if user == "hello" or user == "hi":
        print("Chatbot: Hello! How can I help you today?")

    elif user == "how are you":
        print("Chatbot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Chatbot: My name is Educational Chatbot.")

    # Python Information
    elif user == "what is python?":
        print("Chatbot: Python is a high-level, interpreted and easy-to-learn programming language.")

   
    # Date and Time
    elif user == "time":
        now = datetime.now()
        print("Current Date and Time:", now.strftime("%d-%m-%Y %H:%M:%S"))

    # General Knowledge
    elif user == "india":
        print("Chatbot: New Delhi is the capital of India.")

    elif user == "who is president of india?":
        print("Chatbot: droupadi murmu.")

    elif user == "who created python?":
        print("Chatbot: Python was created by Guido van Rossum.")

    # Help Menu
    elif user == "help":
        print("\nAvailable Commands:")
        print("hello")
        print("how are you")
        print("what is your name")
        print("python")
        print("time")
        print("india")
        print("who created python")
        print("bye")

    # Exit
    elif user == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    # Unknown Input
    else:
        print("Chatbot: Sorry, I don't understand that command.")