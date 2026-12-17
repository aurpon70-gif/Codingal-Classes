import random

try:
    from textblob import TextBlob
    HAS_TEXTBLOB = True
except ImportError:
    HAS_TEXTBLOB = False


MOVIES = [
    {
        "title": "The Secret Garden Adventure",
        "genre": "Adventure",
        "mood": "uplifting",
        "imdb": 7.8,
        "overview": "A curious young explorer uncovers a hidden valley filled with wonder, friendship, and hopeful discoveries."
    },
    {
        "title": "Midnight Signal",
        "genre": "Sci-Fi",
        "mood": "tense",
        "imdb": 8.2,
        "overview": "A radio astronomer receives a strange repeating transmission, sparking an urgent and suspenseful investigation."
    },
    {
        "title": "Sunday Bakeoff",
        "genre": "Comedy",
        "mood": "lighthearted",
        "imdb": 7.4,
        "overview": "Warmhearted rivals compete in a cheerful small-town baking contest full of funny mishaps and sweet moments."
    },
    {
        "title": "Echoes of Winter",
        "genre": "Drama",
        "mood": "emotional",
        "imdb": 8.5,
        "overview": "Two estranged siblings reconnect in a quiet cabin, confronting painful memories while finding genuine healing."
    },
    {
        "title": "Cybernetic Heist",
        "genre": "Action",
        "mood": "exciting",
        "imdb": 7.9,
        "overview": "A sharp crew pulls off a daring high-tech mission against a powerful corporation in a fast-paced thriller."
    },
]


def analyze_sentiment(text: str) -> str:
    """Return sentiment label and polarity score for a movie overview."""
    if HAS_TEXTBLOB:
        score = TextBlob(text).sentiment.polarity
        if score > 0.15:
            label = "Positive"
        elif score < -0.15:
            label = "Negative"
        else:
            label = "Neutral / Mixed"
        return f"{label} ({score:+.2f})"

    # Fallback keyword sentiment analyzer if TextBlob isn't installed
    positive_words = {"wonder", "friendship", "hopeful", "warmhearted", "cheerful", "funny", "sweet", "healing", "daring"}
    negative_words = {"urgent", "suspenseful", "estranged", "painful"}
    words = {w.strip(".,!?").lower() for w in text.split()}
    pos_hits = len(words & positive_words)
    neg_hits = len(words & negative_words)

    if pos_hits > neg_hits:
        return f"Positive (keyword score: +{pos_hits - neg_hits})"
    if neg_hits > pos_hits:
        return f"Negative / Intense (keyword score: -{neg_hits - pos_hits})"
    return "Neutral / Mixed (keyword score: 0)"


def display_movie(movie: dict) -> None:
    """Display structured movie details."""
    sentiment = analyze_sentiment(movie["overview"])
    print("\n" + "=" * 50)
    print(f"Title     : {movie['title']}")
    print(f"Genre     : {movie['genre']}")
    print(f"Mood      : {movie['mood'].capitalize()}")
    print(f"IMDb      : {movie['imdb']}/10")
    print(f"Sentiment : {sentiment}")
    print(f"Overview  : {movie['overview']}")
    print("=" * 50 + "\n")


def filter_movies(genre=None, mood=None, min_imdb=None) -> list:
    """Filter movies by optional genre, mood, and minimum IMDb rating."""
    results = MOVIES
    if genre:
        results = [m for m in results if m["genre"].lower() == genre.lower()]
    if mood:
        results = [m for m in results if m["mood"].lower() == mood.lower()]
    if min_imdb is not None:
        results = [m for m in results if m["imdb"] >= min_imdb]
    return results


def ai_recommend(prompt: str) -> dict | None:
    """Simple AI-style prompt matcher based on keywords, mood, genre, or rating."""
    prompt_lower = prompt.lower()
    best_movie = None
    best_score = -1

    for movie in MOVIES:
        score = 0
        if movie["genre"].lower() in prompt_lower:
            score += 3
        if movie["mood"].lower() in prompt_lower:
            score += 3
        if any(word in prompt_lower for word in ["high rating", "top rated", "best"]) and movie["imdb"] >= 8.0:
            score += 2

        overview_words = {w.strip(".,!?").lower() for w in movie["overview"].split() if len(w) > 4}
        prompt_words = {w.strip(".,!?").lower() for w in prompt_lower.split() if len(w) > 4}
        score += len(overview_words & prompt_words)

        if score > best_score:
            best_score = score
            best_movie = movie

    return best_movie if best_score > 0 else random.choice(MOVIES)


def main():
    print("Welcome to the Movie Recommendation System!")
    while True:
        print("Choose an option:")
        print("1. Random Movie Recommendation")
        print("2. Filter by Genre, Mood, or IMDb Rating")
        print("3. AI-Based Recommendation (describe what you want)")
        print("4. Exit")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            display_movie(random.choice(MOVIES))
        elif choice == "2":
            genre = input("Genre (leave blank for any, e.g., Sci-Fi, Comedy): ").strip() or None
            mood = input("Mood (leave blank for any, e.g., uplifting, tense): ").strip() or None
            rating_raw = input("Minimum IMDb rating (leave blank for any, e.g., 8.0): ").strip()
            min_imdb = float(rating_raw) if rating_raw else None

            matches = filter_movies(genre=genre, mood=mood, min_imdb=min_imdb)
            if matches:
                display_movie(random.choice(matches))
            else:
                print("\nNo movies matched those filters. Try broadening your search!\n")
        elif choice == "3":
            user_prompt = input("Describe the vibe, genre, or story you're in the mood for: ").strip()
            movie = ai_recommend(user_prompt)
            display_movie(movie)
        elif choice == "4":
            print("Goodbye! Enjoy your movie.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()