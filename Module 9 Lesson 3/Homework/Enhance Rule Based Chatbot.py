import random
import re

SIMULATED_WEATHER = {
    "default": "Partly cloudy and 68°F with a light breeze.",
    "new york": "Sunny and 64°F in New York today.",
    "chicago": "Cool and breezy at 55°F with a slight chance of showers.",
    "los angeles": "Clear skies and 75°F in Los Angeles.",
}

SIMULATED_NEWS = [
    "Tech: Open-source tools continue making local AI experiments easier for students.",
    "Science: Researchers share new findings on deep-ocean ecosystems.",
    "Sports: Local tournament qualifiers wrap up ahead of next month's finals.",
]

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the chatbot get promoted? It always had a great response.",
]


def normalize_input(text):
    cleaned = text.lower().strip()
    cleaned = re.sub(r"[^\w\s]", "", cleaned)
    tokens = cleaned.split()
    return cleaned, tokens


def get_weather_response(cleaned_text):
    for city, forecast in SIMULATED_WEATHER.items():
        if city != "default" and city in cleaned_text:
            return f"Weather update: {forecast}"
    return f"Weather update (simulated): {SIMULATED_WEATHER['default']}"


def get_news_response():
    headlines = "\n  - ".join(SIMULATED_NEWS)
    return f"Here are today's simulated news updates:\n  - {headlines}"


def generate_response(user_input):
    cleaned, tokens = normalize_input(user_input)
    token_set = set(tokens)

    if not tokens:
        return "Say something so we can chat! You can ask for weather, news, or a joke."

    if token_set & {"bye", "goodbye", "exit", "quit"}:
        return "Goodbye! Come back anytime you want to chat."

    if token_set & {"hi", "hello", "hey", "greetings"}:
        return "Hello! I can share simulated weather, news updates, or tell you a joke."

    if token_set & {"weather", "forecast", "temperature", "rain"}:
        return get_weather_response(cleaned)

    if token_set & {"news", "headlines", "updates"}:
        return get_news_response()

    if token_set & {"joke", "jokes", "funny"}:
        return random.choice(JOKES)

    return (
        "I'm not sure how to help with that yet. "
        "Try asking about the weather, news updates, or a joke!"
    )


def run_chatbot():
    print("Chatbot ready! Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        reply = generate_response(user_input)
        print(f"Bot: {reply}\n")

        cleaned, tokens = normalize_input(user_input)
        if set(tokens) & {"bye", "goodbye", "exit", "quit"}:
            break


if __name__ == "__main__":
    run_chatbot()