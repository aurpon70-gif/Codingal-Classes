import random

BEATS = {
    "rock": "paper",
    "paper": "scissors",
    "scissors": "rock",
}
CHOICES = list(BEATS.keys())


def choose_ai_move(player_history):
    # On the first couple of rounds, pick randomly
    if len(player_history) < 2:
        return random.choice(CHOICES)

    # 70% of the time, counter the player's most frequent move
    if random.random() < 0.7:
        most_common = max(set(player_history), key=player_history.count)
        return BEATS[most_common]

    # Otherwise, pick randomly to stay unpredictable
    return random.choice(CHOICES)


def get_round_winner(player, ai):
    if player == ai:
        return "tie"
    if BEATS[player] == ai:
        return "player"
    return "ai"


def play_game():
    player_history = []
    scores = {"player": 0, "ai": 0, "tie": 0}

    print("Welcome to Rock Paper Scissors with AI!")
    print("Type 'rock', 'paper', or 'scissors' to play, or 'quit' to stop.\n")

    while True:
        player_move = input("Your move: ").strip().lower()
        if player_move == "quit":
            break
        if player_move not in CHOICES:
            print("Invalid choice. Please enter rock, paper, scissors, or quit.\n")
            continue

        ai_move = choose_ai_move(player_history)
        player_history.append(player_move)

        result = get_round_winner(player_move, ai_move)
        scores[result] += 1

        print(f"AI chose: {ai_move}")
        if result == "tie":
            print("Result: It's a tie!")
        elif result == "player":
            print("Result: You win this round!")
        else:
            print("Result: AI wins this round!")

        print(
            f"Score -> You: {scores['player']} | AI: {scores['ai']} | Ties: {scores['tie']}\n"
        )

    print("Thanks for playing! Final score:")
    print(f"You: {scores['player']} | AI: {scores['ai']} | Ties: {scores['tie']}")


if __name__ == "__main__":
    play_game()