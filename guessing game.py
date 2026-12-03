import random
import string


def play_guessing_game():
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("\n--- NUMBER GUESSING GAME ---")
    print("I picked a number between 1 and 100.")
    print(f"You have {max_attempts} attempts. Fewer attempts = higher score!")

    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts} - Enter guess: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Stay within 1 to 100.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            score = max(100 - (attempts - 1) * 15, 10)
            print(f"Correct! You guessed {secret} in {attempts} attempt(s).")
            print(f"Your Score: {score}/100")
            return

    print(f"\nOut of attempts! The secret number was {secret}. Score: 0/100")


def run_word_counter():
    print("\n--- FILE WORD COUNTER ---")
    filename = input("Enter text filename (e.g., sample.txt): ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found. Make sure it is in the same folder.")
        return

    # Clean punctuation and lowercase everything so 'Python.' and 'python' match
    translator = str.maketrans("", "", string.punctuation)
    clean_text = text.lower().translate(translator)
    words = clean_text.split()

    if not words:
        print("The file is empty.")
        return

    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    # Sort words from highest frequency to lowest
    sorted_words = sorted(word_counts.items(), key=lambda pair: pair[1], reverse=True)

    print(f"\nTotal words: {len(words)}")
    print(f"Unique words: {len(word_counts)}")
    print("\nTop Word Frequencies:")
    for word, count in sorted_words[:10]:
        print(f"  {word}: {count}")


def main():
    while True:
        print("\n==============================")
        print("  PROJECT 02: GAME & COUNTER  ")
        print("==============================")
        print("1. Play Number Guessing Game")
        print("2. Run File Word Counter")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            play_guessing_game()
        elif choice == "2":
            run_word_counter()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")


if __name__ == "__main__":
    main()