import random
words = ['payal', 'write', 'happy','white','right']

secret_word= random.choice(words)
 
guessed_letters = []
max_incorrect_guesses= 6
incorrect_guesses = 0

print("Welcome to Hangman Game!")
print("Guess the word one letter at a time")
print(f"You have {max_incorrect_guesses} incorrect guesses allowed.")
while True:
    display_word= "" 
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + ''
        else:
            display_word+='_'

    print("\nCurrent word: "+ display_word.strip())
    if all(letter in guessed_letters for letter in secret_word):
        print("\n🎉 Congratulation! You guessed the word: ", secret_word)
        break
    
    guess = input("Enter a letter: ").lower()
    
    if len(guess)!= 1 or not guess.isalpha():
        print("Invalid input. Please enter a single alphabet letter.")
    if guess in guessed_letters:
        print("You already guessed that letter. Try a different one.")
    guessed_letters.append(guess)
    if guess in secret_word:
        print("Good guess! ✅")
    else:
        incorrect_guesses+=1
        print("Wrong guess! remaining attempts: ", max_incorrect_guesses-incorrect_guesses)
    if incorrect_guesses>=max_incorrect_guesses:
        print("\nGame over! You ran out of guesses.")
        print("The word was:", secret_word)
        break

