"""
Hangman Game with Visual Progress and Hints
"""

import random

# Hangman visual stages
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    GAME OVER!
    """
]

# Word categories with hints
WORD_CATEGORIES = {
    'animals': {
        'words': ['elephant', 'giraffe', 'penguin', 'dolphin', 'kangaroo', 'tiger', 'leopard', 'cheetah'],
        'hint': 'This is an animal'
    },
    'countries': {
        'words': ['france', 'brazil', 'japan', 'australia', 'canada', 'egypt', 'india', 'mexico'],
        'hint': 'This is a country'
    },
    'fruits': {
        'words': ['banana', 'strawberry', 'pineapple', 'watermelon', 'orange', 'mango', 'blueberry'],
        'hint': 'This is a fruit'
    },
    'programming': {
        'words': ['python', 'javascript', 'computer', 'software', 'algorithm', 'database', 'function'],
        'hint': 'This is related to programming/technology'
    }
}


def get_random_word():
    """Select a random word and its category"""
    category = random.choice(list(WORD_CATEGORIES.keys()))
    word = random.choice(WORD_CATEGORIES[category]['words'])
    hint = WORD_CATEGORIES[category]['hint']
    return word.upper(), category.upper(), hint


def display_game_state(word, guessed_letters, wrong_attempts):
    """Display the current game state"""
    print("\n" + "="*50)
    print(HANGMAN_STAGES[wrong_attempts])
    print("="*50)
    
    # Display the word with guessed letters
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print(f"\nWord: {display_word}")
    print(f"Wrong attempts: {wrong_attempts}/6")
    print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
    print("="*50)


def get_hint(word, guessed_letters, hint_text):
    """Provide a hint to the player"""
    print(f"\n💡 HINT: {hint_text}")
    
    # Reveal a random unguessed letter
    unguessed = [letter for letter in word if letter not in guessed_letters]
    if unguessed:
        revealed_letter = random.choice(unguessed)
        print(f"💡 One letter in the word is: {revealed_letter}")
        return revealed_letter
    return None


def play_hangman():
    """Main game function"""
    print("\n" + "="*50)
    print("🎮 WELCOME TO HANGMAN! 🎮")
    print("="*50)
    print("\nGuess the word one letter at a time.")
    print("You have 6 wrong attempts before the game is over.")
    print("You can type 'hint' to get a hint (only 2 hints allowed).")
    print("="*50)
    
    word, category, hint_text = get_random_word()
    guessed_letters = set()
    wrong_attempts = 0
    max_wrong = 6
    hints_used = 0
    max_hints = 2
    
    print(f"\nCategory: {category}")
    
    while wrong_attempts < max_wrong:
        display_game_state(word, guessed_letters, wrong_attempts)
        
        # Check if player won
        if all(letter in guessed_letters for letter in word):
            print("\n" + "🎉"*20)
            print("🎉 CONGRATULATIONS! YOU WON! 🎉")
            print("🎉"*20)
            print(f"\nThe word was: {word}")
            return True
        
        # Get player input
        guess = input("\nEnter a letter (or 'hint' for a hint): ").upper().strip()
        
        # Handle hint request
        if guess == 'HINT':
            if hints_used < max_hints:
                revealed = get_hint(word, guessed_letters, hint_text)
                if revealed:
                    guessed_letters.add(revealed)
                    hints_used += 1
                    print(f"Hints remaining: {max_hints - hints_used}")
            else:
                print("❌ No more hints available!")
            continue
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!")
            continue
        
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter!")
            continue
        
        # Process the guess
        guessed_letters.add(guess)
        
        if guess in word:
            print(f"✅ Correct! '{guess}' is in the word!")
        else:
            wrong_attempts += 1
            print(f"❌ Wrong! '{guess}' is not in the word.")
    
    # Game over
    display_game_state(word, guessed_letters, wrong_attempts)
    print("\n" + "💀"*20)
    print("💀 GAME OVER! YOU LOST! 💀")
    print("💀"*20)
    print(f"\nThe word was: {word}")
    return False


def main():
    """Main function to run the game"""
    while True:
        play_hangman()
        
        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()
        if play_again not in ['yes', 'y']:
            print("\n" + "="*50)
            print("Thanks for playing Hangman! Goodbye! 👋")
            print("="*50)
            break


if __name__ == "__main__":
    main()