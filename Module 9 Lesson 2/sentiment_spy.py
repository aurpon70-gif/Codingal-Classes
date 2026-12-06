
import colorama
from colorama import Fore, Style
from textblob import TextBlob

POSITIVE, NEGATIVE = 0.25, -0.25

LOOKS = {
    "Positive": (Fore.GREEN, "😊"),
    "Negative": (Fore.RED, "😢"),
    "Neutral": (Fore.YELLOW, "😐")
}

colorama.init()

print(f"{Fore.CYAN}👋🎉 Welcome to Sentiment Spy! 🕵️{Style.RESET_ALL}")

user_name = input(f"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL}").strip() or "Mystery Agent"

history = []

print(f"\n{Fore.CYAN}Hello, Agent {user_name}!")
print("I will analyze your sentences with TextBlob and show you the sentiment. 🔍")
print(f"Positive means a score above {POSITIVE}, Negative means a score below {NEGATIVE}.")
print(f"Type {Fore.YELLOW}'reset'{Fore.CYAN}, {Fore.YELLOW}'history'{Fore.CYAN}, or {Fore.YELLOW}'exit'{Fore.CYAN} to quit.{Style.RESET_ALL}\n")


def analyze(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > POSITIVE:
        sentiment_type = "Positive"
    elif polarity < NEGATIVE:
        sentiment_type = "Negative"
    else:
        sentiment_type = "Neutral"

    clues = [
        f"{' '.join(item[0])} {item[1]:+.2f}"
        for item in blob.sentiment_assessments.assessments
    ]

    return polarity, sentiment_type, clues


while True:
    user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()
    command = user_input.lower()

    if not user_input:
        print(f"{Fore.RED}Please enter some text or a valid command.{Style.RESET_ALL}")

    elif command == "exit":
        print(f"\n{Fore.BLUE}🚪 Exiting Sentiment Spy. Farewell, Agent {user_name}! 🏁{Style.RESET_ALL}")
        break

    elif command == "reset":
        history.clear()
        print(f"{Fore.CYAN}🎉 All conversation history cleared!{Style.RESET_ALL}")

    elif command == "history":
        if history:
            print(f"{Fore.CYAN}📜 Conversation History:{Style.RESET_ALL}")

            for number, (text, polarity, sentiment_type) in enumerate(history, start=1):
                color, emoji = LOOKS[sentiment_type]
                print(f"{number}. {color}{emoji} {text} (Polarity: {polarity:.2f}, {sentiment_type}){Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}No conversation history yet.{Style.RESET_ALL}")

    else:
        try:
            polarity, sentiment_type, clues = analyze(user_input)

            history.append((user_input, polarity, sentiment_type))

            color, emoji = LOOKS[sentiment_type]

            print(f"{color}{emoji} {sentiment_type} sentiment detected! (Polarity: {polarity:.2f}){Style.RESET_ALL}")

            print(f"   Clues: {', '.join(clues) or 'no words it knows'}")

        except Exception as e:
            print(f"{Fore.RED}Error during analysis: {e}{Style.RESET_ALL}")
