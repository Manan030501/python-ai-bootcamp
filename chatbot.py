# Week 1 Project: Rule-Based CLI Assistant
message_count = 0

print("Bot: Hello! I am your Week 1 AI Assistant. Type 'quit' to exit.")

while True:
    user_input = input("You: ").strip().lower()

    if user_input == "":
        print("Bot: You didn't type anything! Ask me a question.")
        continue

    if user_input == "quit" or user_input == "exit":
        print(f"Bot: Goodbye! We exchanged {message_count} messages today.")
        break

    message_count += 1

    if "hello" in user_input or "hi" in user_input:
        print("Bot: Hey there! How is your Python bootcamp going?")
    elif "python" in user_input:
        print("Bot: Python is the core language for AI engineering. Keep practicing!")
    elif "help" in user_input:
        print("Bot: Try asking me about 'python', saying 'hello', or typing 'quit'.")
    else:
        print("Bot: I'm still a Week 1 rule-based bot—I don't know that one yet!")