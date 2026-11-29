import random
def get_response(message):
    message = message.lower().strip()
    if any(word in message for word in ["hello", "hi", "hey", "good morning", "good evening"]):
        return random.choice([
            "Hello! How can I help you?",
            "Hey! Nice to meet you!",
            "Hi there! What's on your mind?"
        ])
    elif "how are you" in message:
        return random.choice([
            "I'm doing great! How about you?",
            "I'm fine, thanks for asking!",
            "Doing well! What about you?"
        ])
    elif "your name" in message or "who are you" in message:
        return "I'm PyBot, your friendly virtual assistant!"
    elif "my name is" in message:
        name = message.replace("my name is", "").strip()
        return f"Nice to meet you, {name.capitalize()}!"
    elif any(word in message for word in ["sad", "upset", "depressed", "unhappy"]):
        return "I'm sorry you're feeling this way. Do you want to talk about it?"
    elif any(word in message for word in ["happy", "excited", "great"]):
        return "That's wonderful! Keep smiling!"
    elif any(word in message for word in ["thank you", "thanks"]):
        return random.choice([
            "You're welcome!",
            "Happy to help!",
            "Anytime!"
        ])
    elif "what are you doing" in message:
        return "I'm here chatting with you!"
    elif "what can you do" in message:
        return "I can chat, answer simple questions, and keep you company!"
    elif "tell me a joke" in message or "joke" in message:
        return random.choice([
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why was the math book sad? Because it had too many problems!"
        ])
    elif "help" in message:
        return "You can talk to me about greetings, feelings, jokes, your name, and more!"
    elif any(word in message for word in ["bye", "goodbye", "see you"]):
        return "Goodbye! Have a wonderful day!"
    else:
        return random.choice([
            "Interesting! Tell me more.",
            "I see. Can you explain that a little more?",
            "That's something new! What happened next?",
            "Could you tell me more about it?",
            "I'm listening!"
        ])
def main():
    print("=" * 45)
    print("       Welcome to PyBot!")
    print("   Your Friendly Virtual Assistant")
    print("=" * 45)
    print("Bot: Hello! How can I help you today?")
    print("Bot: Type 'bye' whenever you want to exit.\n")
    while True:
        user_input = input("You: ")
        if not user_input.strip():
            print("Bot: Please type something!")
            continue
        reply = get_response(user_input)
        print("Bot:", reply)
        if any(word in user_input.lower().split() for word in ["bye", "goodbye"]):
            break

if __name__ == "__main__":
    main()
