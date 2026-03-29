import random

words = ["python", "developer", "hangman", "programming", "data"]
word = random.choice(words)

guessed = ["_"] * len(word)
attempts = 6
used_letters = []

print("🎮 Welcome to Hangman!")

while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Used letters:", used_letters)
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    if guess in used_letters:
        print("Already used!")
        continue

    used_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        print("Wrong!")
        attempts -= 1

    # Hint system
    if attempts == 3:
        print("Hint: Word length is", len(word))

# Result
if "_" not in guessed:
    print("\n You WON! Word was:", word)
else:
    print("\n You LOST! Word was:", word)