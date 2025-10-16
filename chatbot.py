def bot_response(user_input):
    user_input=user_input.lower()

    if "hi" in user_input or "hello" in user_input:
        return "Hi! there"
    elif "how are you" in user_input:
        return "I am fine, Thanks"
    elif "bye" in user_input:
        return "Goodbye! have nice day"
    else:
        return "I din't understand"
    

print("I am chatbot!")

while True:
    user_input=input("You: ")

    if "bye" in user_input.lower():
        print("ChatBot:",bot_response(user_input))
        break

    response=bot_response(user_input)
    print("ChatBot:", response)