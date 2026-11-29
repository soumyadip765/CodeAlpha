import random
WORDS = ["python", "variable", "function", "keyboard", "program"]
MAX_WRONG = 6
def display_word(word, guessed):
    """Show guessed letters and underscores for the rest, e.g. p _ t h _ n"""
    return " ".join(letter if letter in guessed else "_" for letter in word)
def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0
    print("=== Welcome to Hangman! ===")
    print(f"The word has {len(word)} letters. You get {MAX_WRONG} wrong guesses.")
    while wrong < MAX_WRONG:
        print("\nWord:", display_word(word, guessed))
        print("Guessed letters:", ", ".join(sorted(guessed)) or "none")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed:
            print("You already guessed that letter.")
            continue
        guessed.append(guess)
        if guess in word:
            print("Good guess!")
            if all(letter in guessed for letter in word):
                print(f"\nYou won! The word was '{word}'.")
                return
        else:
            wrong += 1
            print("Wrong guess!")
    print(f"\nGame over! The word was '{word}'.")

if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break