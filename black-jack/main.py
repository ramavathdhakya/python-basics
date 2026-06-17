import random

cards = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def get_card():
    return random.choice(cards)

def declare_winner(user_s, computer_s):
    print("\n🏆 Final Result 🏆")
    if user_s == computer_s:
        print("🤝 It's a Draw!")
    elif user_s == 21:
        print("🎉 You got BLACKJACK! 🎉")
    elif computer_s == 21:
        print("💻 Computer wins with BLACKJACK!")
    elif computer_s > 21:
        print("🔥 You win! Computer busted 💥")
    elif user_s > 21:
        print("💔 You busted! Computer wins")
    elif user_s > computer_s:
        print("👏 You win with higher score!")
    else:
        print(f"😢 You lose... Computer scored {computer_s}")

user_cards = [get_card(), get_card()]
computer_cards = [get_card(), get_card()]

game_finished = False

while not game_finished:
    user_score = sum(user_cards)
    computer_score = sum(computer_cards)

    print("\n==============================")
    print(f"🃏 Your cards: {user_cards}   ➡️  Score: {user_score}")
    print(f"🤖 Computer shows: [{computer_cards[0]}, ?]")
    print("==============================")

    if user_score > 21:
        declare_winner(user_score, computer_score)
        break

    another_card = input("👉 Do you want another card? (y/n): ").lower()
    if another_card == "y":
        user_cards.append(get_card())
    else:
        while computer_score < 17:
            computer_cards.append(get_card())
            computer_score = sum(computer_cards)

        print("\n💻 Computer's full hand:", computer_cards)
        print(f"➡️ Computer's score: {computer_score}")
        declare_winner(user_score, computer_score)
        game_finished = True
