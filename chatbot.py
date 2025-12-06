from nlp_utils import extract_keywords
from recommend import recommend_place

print("🌍 AI Travel Recommendation Chatbot")
print("Ask me things like:")
print("- I want a low budget mountain trip")
print("- Suggest me a beach place")
print("- Recommend a nature destination\n")

while True:
    message = input("You: ")

    if message.lower() in ["exit", "quit", "bye"]:
        print("Bot: Have a great trip! ✈️")
        break

    extracted = extract_keywords(message)
    place_type = extracted["type"]
    budget = extracted["budget"]

    suggestions = recommend_place(place_type, budget)

    if suggestions:
        print("\nBot: Here are some great travel recommendations:\n")
        for place in suggestions:
            print(f"🏖 {place['name']}")
            print(f"   Best Time: {place['best_time']}")
            print(f"   Activities: {', '.join(place['activities'])}\n")
    else:
        print("Bot: Sorry, I couldn't find anything for that preference.\n")
