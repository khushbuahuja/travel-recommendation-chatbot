import json

def load_places():
    with open("data/places.json") as f:
        return json.load(f)

def recommend_place(place_type=None, budget=None):
    places = load_places()
    results = []

    for place in places:
        if (place_type is None or place["type"] == place_type) and \
           (budget is None or place["budget"] == budget):
            results.append(place)

    return results
