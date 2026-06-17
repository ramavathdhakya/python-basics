import random

logo = """                                                                                                                                        
  _  _            _                ___                _              ___                
 | \| |_  _ _ __ | |__  ___ _ _   / __|_  _ ___ _____(_)_ _  __ _   / __|__ _ _ __  ___ 
 | .` | || | '  \| '_ \/ -_) '_| | (_ | || / -_|_-<_-< | ' \/ _` | | (_ / _` | '  \/ -_)
 |_|\_|\_,_|_|_|_|_.__/\___|_|    \___|\_,_\___/__/__/_|_||_\__, |  \___\__,_|_|_|_\___|
                                                            |___/                       
"""

def set_level(u):
    if u == "hard":
        return 5
    elif u == "moderate":
        return 7
    else:
        return 10

def check_answer(u_g, a):
    if u_g == a:
        print(f"🎉 Correct! The answer was {a}. You win!")
        return True
    elif u_g > a:
        print("📈 Too High!")
        return False
    else:
        print("📉 Too Low!")
        return False

def play_game():
    print(logo)
    print("🎮 Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    difficulty = input("Choose a difficulty (easy/moderate/hard): ").lower()
    lives = set_level(difficulty)
    answer = random.randint(1, 100)

    while lives > 0:
        print(f"\n❤️ You have {lives} attempts remaining.")
        user_guess = int(input("👉 Make a guess: "))
        correct = check_answer(user_guess, answer)
        if correct:
            break
        lives -= 1

    if lives == 0:
        print(f"💀 You ran out of lives. The correct answer was {answer}.")

def main():
    while True:
        play_game()
        again = input("\n🔄 Do you want to play again? (y/n): ").lower()
        if again != "y":
            print("👋 Thanks for playing! See you next time!")
            break

main()
