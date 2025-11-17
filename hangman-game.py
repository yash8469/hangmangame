import random

WORDS = ["python","hangman","developer","algorithm","video","notebook","keyboard","function","variable"]
def choose_word():
    return random.choice(WORDS)

def display_state(secret, guessed_letters, attempts_left):
    revealed = " ".join([c if c in guessed_letters else "_" for c in secret])
    print("\nWord:", revealed)
    print("Attempts left:", attempts_left)
    print("Guessed letters:", " ".join(sorted(guessed_letters)))
    print()

def play():
    secret = choose_word()
    guessed = set()
    attempts = 7
    print("Welcome to Hangman!\n")
    while True:
        display_state(secret, guessed, attempts)
        if all(c in guessed for c in secret):
            print("You won! The word was:", secret)
            break
        if attempts == 0:
            print("You lost! The word was:", secret)
            break
        guess = input("Enter a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single valid letter.")
            continue
        if guess in guessed:
            print("Already guessed.")
            continue
        guessed.add(guess)
        if guess not in secret:
            attempts -= 1
            print(f"'{guess}' is not in the word.")

def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != 'y':
            break

main()
