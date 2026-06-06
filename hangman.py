import random


words = [
    "python", "school", "planet", "orange", "window",
    "garden", "basket", "camera", "silver", "rocket",
    "pencil", "bridge", "forest", "castle", "market",
    "flower", "banana", "pirate", "doctor", "animal",
    "guitar", "island", "jungle", "monkey", "pocket",
    "river", "summer", "winter", "yellow", "friend",
    "butter", "cheese", "cookie", "dragon", "engine",
    "family", "hammer", "letter", "mirror", "number",
    "puzzle", "rabbit", "soccer", "tunnel", "village",
]

max_incorrect_guesses = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")
print(f"You can make {max_incorrect_guesses} incorrect guesses.")
print("One or two letters will be revealed at the start.\n")

while True:
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0

    letters_to_reveal = random.randint(1, 2)
    revealed_letters = random.sample(list(set(secret_word)), letters_to_reveal)

    for letter in revealed_letters:
        guessed_letters.append(letter)

    print("New word!")

    while incorrect_guesses < max_incorrect_guesses:
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word.strip())
        print("Guessed letters:", " ".join(guessed_letters))
        print("Incorrect guesses left:", max_incorrect_guesses - incorrect_guesses)

        if "_" not in display_word:
            print("\nCongratulations! You guessed the word:", secret_word)
            break

        guess = input("Enter a letter: ").lower()
        print()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter only.\n")
        elif guess in guessed_letters:
            print("You already guessed that letter.\n")
        else:
            guessed_letters.append(guess)

            if guess in secret_word:
                print("Good guess!\n")
            else:
                incorrect_guesses += 1
                print("Wrong guess!\n")

                if incorrect_guesses == max_incorrect_guesses:
                    print("Game over! The word was:", secret_word)
                    break

    play_again = input("\nDo you want to guess another word? (yes/no): ").lower()
    print()

    if play_again != "yes":
        print("Thanks for playing Hangman!")
        break
