import json
import random
from utils.search_ddg import search_duckduckgo
from utils.search_wiki import search_wikipedia

with open("intents.json") as file:
    intents = json.load(file)

def check_intents(user_input):
    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            if pattern.lower() in user_input.lower():
                return random.choice(intent["responses"])
    return None

print("Chatbot is running! Type 'quit' to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break

    # 1️⃣ Check predefined intents
    response = check_intents(user_input)

    # 2️⃣ If not found, try Wikipedia
    if not response:
        response = search_wikipedia(user_input)

    # 3️⃣ If Wikipedia fails, try DuckDuckGo
    if not response:
        response = search_duckduckgo(user_input)

    print("Bot:", response)
