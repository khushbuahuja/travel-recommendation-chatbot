🌍 AI Travel Recommendation Chatbot

An intelligent travel recommendation chatbot that suggests destinations based on user preferences such as mountains, beaches, budget, and nature.
Built using Python, simple NLP, and a rule-based recommendation engine.


🚀 Features
1.Understands User Preferences (NLP)
 Detects destination type: mountain, beach, heritage, nature
 Detects budget: low, medium, high
2.Destination Recommendations
  Suggests places that match user interests
  Fully offline (uses local JSON dataset)
3.Detailed Information
  Best time to visit
  Activities available
4.Beginner-Friendly Architecture
  Clean modular design (NLP + Recommendation Engine + Chatbot)
 
🛠 Tech Stack
Python 3
JSON for dataset storage
Rule-based NLP (no external ML model)
Simple modular architecture

📂 Project Structure
travel-recommendation-chatbot/
│
├── chatbot.py
├── recommend.py
├── nlp_utils.py
├── README.md
│
└── data/
    └── places.json

▶️ How to Run
Install Python 3.10 or above.
Navigate to the project folder:
cd Desktop/Travel-recommendation-chatbot
Run the chatbot:
python3 chatbot.py


💬 Example Conversation
User: I want a low budget mountain trip
Bot: Manali, Jaipur
User: Suggest a beach place
Bot: Goa