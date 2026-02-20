def chatbot():
    print("🤖 Welcome to Customer Service Chatbot!")
    print("Type 'exit' to end the chat.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("Bot: Thank you! Have a great day 😊")
            break

        elif "hello" in user_input or "hi" in user_input:
            print("Bot: Hello! How can I help you today?")

        elif "order" in user_input:
            print("Bot: Please provide your order ID to check the status.")

        elif "refund" in user_input:
            print("Bot: Our refund policy allows returns within 7 days.")

        elif "contact" in user_input:
            print("Bot: You can contact us at support@example.com.")

        else:
            print("Bot: Sorry, I didn’t understand that. Can you rephrase?")
            
chatbot()
