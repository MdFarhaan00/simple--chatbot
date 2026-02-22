# simple_chatbot.py

print("Chatbot: Hello! I am your study chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Chatbot: Hello! How can I help you?")
        
    elif "name" in user:
        print("Chatbot: I am a Python chatbot created by a student.")
        
    elif "study" in user:
        print("Chatbot: Stay consistent. Small daily progress matters!")
        
    elif "time" in user:
        import datetime
        now = datetime.datetime.now()
        print("Chatbot:", now.strftime("%H:%M:%S"))
        
    elif user == "bye":
        print("Chatbot: Goodbye! Keep coding 🚀")
        break
        
    else:
        print("Chatbot: Sorry, I don't understand that yet.")