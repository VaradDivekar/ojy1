import random
import os


word_bank = {
    "Anime": ["Naruto", "Bleach", "SoloLeveling", "OnePiece"],
    "Games": ["Pokemon", "Minecraft", "Valorant", "Fortnite"]
}

stages = [
"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]

MAX_WRONG = 6



def clear():
    os.system("cls" if os.name == "nt" else "clear")



def play_game():

    category = random.choice(list(word_bank.keys()))
    word = random.choice(word_bank[category]).lower()

    guessed_letters = []
    wrong_guesses = 0

    while wrong_guesses < MAX_WRONG:

        clear()
        print("🎮 HANGMAN GAME")
        print(f"📂 Category: {category}")
        print(stages[wrong_guesses])

        
        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("❤️ Lives Left:", MAX_WRONG - wrong_guesses)
        print("🔤 Guessed Letters:", " ".join(guessed_letters))

       
        if "_" not in display:
            print("\n🏆 CONGRATULATIONS! YOU WON!")
            return

        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            input("❌ Enter ONE alphabet only! (Press Enter)")
            continue

        if guess in guessed_letters:
            input("⚠️ Already guessed! (Press Enter)")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            wrong_guesses += 1
            input("❌ Wrong Guess! (Press Enter)")
        else:
            input("✅ Correct Guess! (Press Enter)")

 
    clear()
    print(stages[wrong_guesses])
    print("💀 GAME OVER!")
    print("Correct word was:", word.capitalize())



while True:
    play_game()
    again = input("\nPlay Again? (y/n): ").lower()
    if again != "y":
        print("👋 Thanks for playing!")
        break