import time, pandas as pd
from textblob import TextBlob
from colorama import init, Fore
init(autoreset=True)

try: 
    df = pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    print(Fore.RED + "Error: The file 'imdb_top_1000.csv' was not found."); 
    raise SystemExit
genres = sorted({g.strip() for xs in df["Genre"].dropna().str.split(", ") for g in xs})

def dots():
    for _ in range(3): print(Fore.YELLOW + ".", end="", flush=True); time.sleep(0.5)

def senti(p): return "Positive" if p>0 else "Negative" if p<0 else "Neutral"

def recommend(genre=None, mood=None, rating=None, n=5):
    d = df
    if genre: 
        d = d[d["Genre"].str.contains(genre, case=False, na=False)]
    if rating is not None: 
        d = d[d["IMDB_Rating"] >= rating]
    if d.empty: 
        return "No suitable movie recommendations found."
    d, need_nonneg, out = d.sample(frac=1).reset_index(drop=True), bool(mood), []
    for _, r in d.iterrows():
        ov = r.get("Overview")
        if pd.isna(ov): 
            continue
        pol = TextBlob(ov).sentiment.polarity
        if (not need_nonneg) or pol >= 0:
            out.append((r["Series_Title"], pol))
            if len(out) == n: 
                break
    return out if out else "No suitable movie recommendations found."

def show(recs, name):
    if isinstance(recs, str):
        print(Fore.RED + recs)
        return
    print(Fore.YELLOW + f"\n Movies recommended for {name}:")
    for i, (t, p) in enumerate(recs, 1):
        print(f"{Fore.CYAN}{i}. {t} (Polarity: {p:.2f}, {senti(p)})")

def get_genre():
    print(Fore.GREEN + "Available genres:")
    for i, g in enumerate(genres, 1): print(f"{Fore.CYAN}{i}. {g}")
    print()
    while True:
        x = input(Fore.YELLOW + "Select a genre by number: ")
        if x.isdigit() and 1 <= int(x) <= len(genres): return genres[int(x) - 1]
        x = x.title()
        if x in genres: return x
        print(Fore.RED + "Invalid selection. Please try again.")

def get_rating():
    while True:
        x = input(Fore.YELLOW + "Enter the minimum rating (e.g., 7.5): ")
        if x.lower() == "skip": return None
        try:
            r = float(x)
            if 7.6 <= r <= 9.3: return r
            print(Fore.RED + "Rating must be between 7.6 and 9.3. Please try again.")
        except ValueError:
            print(Fore.RED + "Invalid rating. Please enter a number.")

print(Fore.BLUE + "Welcome to the AI Movie Recommender!")      
name = input(Fore.YELLOW + "Enter your name: ")
print(f"\n{Fore.GREEN}Hello, {name}!")
print(Fore.BLUE + "Let's get started with your movie recommendations!")

genre = get_genre()
mood = input(Fore.YELLOW + "Enter your mood (e.g., happy, sad): ").strip().lower()
print(Fore.BLUE + "Analyzing your mood....", end="", flush=True); dots()
mp = TextBlob(mood).sentiment.polarity
md = "Positive" if mp > 0 else "Negative" if mp < 0 else "Neutral"
print(f"\n{Fore.GREEN}Your mood is {md} (polarity: {mp:.2f})")

rating = get_rating()
print(f"{Fore.BLUE}\nFinding movies for you", end="", flush=True); dots()
recs = recommend(genre=genre, mood=mood, rating=rating, n=5)
print(Fore.RED + recs + "\n") if isinstance(recs, str) else show(recs, name)

while True:
    a = input(Fore.YELLOW + "Do you want to get more recommendations? (yes/no): ").strip().lower()
    if a == "no":
        print(Fore.GREEN + f"\nEnjoy your movie picks, {name}! 🎬🍿\n"); break
    if a == "yes":
        recs = recommend(genre=genre, mood=mood, rating=rating, n=5)
        print(Fore.RED + recs + "\n") if isinstance(recs, str) else show(recs, name)
    else:
        print(Fore.RED + "Invalid choice. Try again.\n")

        




      