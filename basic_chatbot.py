def chatbot_response(message):
    message = message.lower().strip()

    if message == "hello" or message == "hi" or message == "hey":
        return "Hi! Nice to meet you."
    elif message == "how are you" or message == "how are you doing":
        return "I'm fine, thanks! How about you?"
    elif message == "what is your name" or message == "what's your name":
        return "I'm a simple Python chatbot."
    elif message == "what can you do":
        return "I can chat with you and respond to some simple questions."
    elif message == "good morning":
        return "Good morning! Have a great day."
    elif message == "good afternoon":
        return "Good afternoon! How is your day going?"
    elif message == "good night":
        return "Good night! Sleep well."
    elif message == "thank you" or message == "thanks":
        return "You're welcome!"
    elif message == "help":
        return "You can say hello, ask how I am, ask my name, or say bye."
    elif message == "bye" or message == "goodbye" or message == "see you":
        return "Goodbye! See you next time."
    else:
        return "Sorry, I don't understand that."

print("Chatbot pro")
print("Type 'bye' to exit.")

while True:
    user_message = input("You: ")
    reply = chatbot_response(user_message)
    print("Bot:", reply)

    if user_message.lower().strip() == "bye":
        break
