import re

def extract_keywords(message):
    message = message.lower()

    keywords = {
        "mountains": ["mountain", "mountains", "snow", "cold", "hills", "hill station"],
        "beach": ["beach", "sea", "water", "sun", "ocean", "coast"],
        "heritage": ["heritage", "culture", "monument", "history", "fort", "palace", "traditional"],
        "nature": ["nature", "green", "forest", "peaceful", "calm", "relax", "serene"],
        "budget_low": ["cheap", "low budget", "budget", "affordable"],
        "budget_medium": ["mid", "medium", "normal"],
        "budget_high": ["luxury", "expensive", "high budget"]
    }

    extracted = {"type": None, "budget": None}

    for key, words in keywords.items():
        for word in words:
            if word in message:
                if "budget" in key:
                    extracted["budget"] = key.replace("budget_", "")
                else:
                    extracted["type"] = key

    return extracted
