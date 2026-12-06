def chatbot():
    print("Chatbot: Hello! I am a simple chatbot.")
    print("Chatbot: Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower().strip()

        if "hello" in user:
            print("Chatbot: Hi!")

        elif "how are you" in user:
            print("Chatbot: I'm fine, thanks!")

        elif "bye" in user:
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: I don't understand.")


chatbot()
