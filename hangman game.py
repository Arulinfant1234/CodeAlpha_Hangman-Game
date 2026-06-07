import random

def play_hangman():
    words = ["python", "programming", "hangman", "computer", "science"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses_left = 6
    print("Welcome to Hangman!")
    print(f"The word has {len(secret_word)} letters.")
    
    while incorrect_guesses_left > 0:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord: " + display_word.strip())
        print(f"Incorrect guesses left: {incorrect_guesses_left}")
        print(f"Guessed letters: {', '.join(guessed_letters)}")
        
        if "_" not in display_word:
            print("\nCongratulations! You won!")
            print(f"The word was: {secret_word}")
            return

        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses_left -= 1
            print(f"Sorry, '{guess}' is not in the word.")
            
    print("\nGame Over!")
    print(f"You ran out of guesses. The word was: {secret_word}")

if __name__ == "__main__":
    play_hangman()
