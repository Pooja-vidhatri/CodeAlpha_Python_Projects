def chatbot():
    print("🤖 Basic Chatbot")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm doing well, thank you!")

        elif user == "what is your name":
            print("Bot: I'm a Python chatbot.")

        elif user == "who created you":
            print("Bot: I was created as a CodeAlpha internship project.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()