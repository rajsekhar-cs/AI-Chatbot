#!/usr/bin/env python
# coding: utf-8

# In[3]:


import nltk
from nltk.tokenize import word_tokenize
from datetime import datetime

# Download required resources (only needed the first time)
nltk.download('punkt')
nltk.download('punkt_tab')

print("=" * 50)
print("           🤖 AI CHATBOT")
print("=" * 50)
print("Type 'bye' to end the chat.\n")


def chatbot_response(user_input):

    tokens = word_tokenize(user_input.lower())

    # Greetings
    if any(word in tokens for word in ["hi", "hello", "hey"]):
        return "Hello! How can I help you today?"

    # Asking name
    elif "name" in tokens:
        return "My name is AI Chatbot."

    # Asking who are you
    elif "who" in tokens and "you" in tokens:
        return "I am a simple AI chatbot created using Python and NLTK."

    # Date
    elif "date" in tokens:
        return f"Today's date is {datetime.now().strftime('%d-%m-%Y')}"

    # Time
    elif "time" in tokens:
        return f"Current time is {datetime.now().strftime('%H:%M:%S')}"

    # Help
    elif "help" in tokens:
        return (
            "You can ask me:\n"
            "- What is your name?\n"
            "- Who are you?\n"
            "- Tell me the date\n"
            "- Tell me the time\n"
            "- Say hi\n"
            "- Thank you"
        )

    # Thanks
    elif "thanks" in tokens or "thank" in tokens:
        return "You're welcome!"

    # How are you
    elif "how" in tokens and "are" in tokens and "you" in tokens:
        return "I'm doing great! Thanks for asking."

    # Creator
    elif "creator" in tokens or "created" in tokens:
        return "I was created using Python and NLTK."

    # Exit
    elif "bye" in tokens:
        return "Goodbye! Have a great day."

    # Default response
    else:
        return "Sorry, I don't understand that. Please try asking something else."


# Main Chat Loop
while True:

    user_input = input("You: ")

    response = chatbot_response(user_input)

    print("Bot:", response)

    if response == "Goodbye! Have a great day.":
        break


# In[ ]:




