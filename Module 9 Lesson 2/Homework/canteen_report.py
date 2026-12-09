# ================================
# CANTEEN FEEDBACK REPORT
# ================================

# ---------- SETUP (given to you) ----------
from textblob import TextBlob

POSITIVE, NEGATIVE = 0.25, -0.25
feedback = [
    "The pasta was delicious and the staff were friendly.",
    "The queue was too long and the soup was cold.",
    "Lunch was okay.",
    "I love the new fruit salad!",
    "The chairs are broken and the room is dirty.",
    "Great, they forgot my order again.",
    "The pizza on Friday is amazing.",
    "Food is served at noon.",
]
print(f"{len(feedback)} feedback cards")

# ---------- PART 1: score every card ----------
print("\nPART 1: Scores")
# YOUR CODE HERE
# Make a list called scores: the polarity of every card, in the same order as feedback.
# Then print every card with its score, the score first with a sign and 2 decimals.

# ---------- PART 2: moods and counts ----------
print("\nPART 2: Moods")
# YOUR CODE HERE
# Make a list called moods: "Positive" above POSITIVE, "Negative" below NEGATIVE, otherwise "Neutral".
# Then print how many cards have each mood, in the order Positive, Neutral, Negative.

# ---------- PART 3: best and worst ----------
print("\nPART 3: Best and worst")
# YOUR CODE HERE
# Find the POSITION of the highest score (best) and of the lowest score (worst).
# Print each one's score and its card.

# ---------- PART 4: why the worst card scored low ----------
print("\nPART 4: Clues for the worst card")
# YOUR CODE HERE
# Print every clue word of the worst card with its score, like in Sentiment Spy.
