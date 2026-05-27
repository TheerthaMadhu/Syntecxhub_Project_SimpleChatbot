# ============================================
# Simple Rule-Based Chatbot
# File Name: chatbot.py
# Run in VS Code using:
# python chatbot.py
# ============================================

import re
from datetime import datetime

# ============================================
# Knowledge Base
# ============================================

knowledge_base = {
    "python": "Python is a high-level programming language used for web development, AI, data science, and automation.",
    "ai": "Artificial Intelligence (AI) enables machines to simulate human intelligence.",
    "machine learning": "Machine Learning is a branch of AI where systems learn from data.",
    "nlp": "Natural Language Processing (NLP) helps computers understand human language.",
    "compiler": "A compiler converts source code into machine code.",
    "database": "A database is an organized collection of data.",
    "html": "HTML is used to create web pages.",
    "css": "CSS is used to style web pages.",
    "java": "Java is an object-oriented programming language."
}

# ============================================
# Conversation Log File
# ============================================

LOG_FILE = "chat_history.txt"

# ============================================
# Function to Save Chat History
# ============================================

def save_chat(user_msg, bot_msg):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"\n[{time}]")
        file.write(f"\nUser: {user_msg}")
        file.write(f"\nBot : {bot_msg}\n")

# ============================================
# Bot Response Function
# ============================================

def chatbot_response(user_input):

    user_input = user_input.lower()

    # Greeting Intent
    greetings = [
        "hello", "hi", "hey", "good morning",
        "good evening", "good afternoon"
    ]

    for word in greetings:
        if word in user_input:
            return "Hello! How can I help you today?"

    # Help Intent
    if "help" in user_input:
        return (
            "I can help you with:\n"
            "- Greetings\n"
            "- Small talk\n"
            "- Domain questions\n"
            "- AI, Python, Compiler, NLP, Database etc."
        )

    # Small Talk Intent
    if "how are you" in user_input:
        return "I'm doing great! Thanks for asking."

    if "your name" in user_input:
        return "I am a Simple Rule-Based Chatbot."

    if "who created you" in user_input:
        return "I was created using Python."

    if "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day."

    # Knowledge Base Questions
    for topic in knowledge_base:
        pattern = r"\b" + re.escape(topic) + r"\b"
        if re.search(pattern, user_input):
            return knowledge_base[topic]

    # Default Response
    return "Sorry, I don't understand that. Type 'help' to know what I can do."

# ============================================
# Main Chatbot Program
# ============================================

print("====================================")
print("   SIMPLE RULE-BASED CHATBOT")
print("====================================")
print("Type 'bye' or 'exit' to stop.\n")

while True:

    user_message = input("You : ")

    bot_reply = chatbot_response(user_message)

    print("Bot :", bot_reply)

    # Save chat history
    save_chat(user_message, bot_reply)

    # Exit Condition
    if user_message.lower() in ["bye", "exit"]:
        break