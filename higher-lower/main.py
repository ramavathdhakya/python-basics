import random

game_data = [
    {"name": "Instagram", "value": 670, "description": "Social media platform", "country": "United States"},
    {"name": "Cristiano Ronaldo", "value": 620, "description": "Footballer", "country": "Portugal"},
    {"name": "Lionel Messi", "value": 500, "description": "Footballer", "country": "Argentina"},
    {"name": "Selena Gomez", "value": 430, "description": "Musician and actress", "country": "United States"},
    {"name": "Kylie Jenner", "value": 400, "description": "Media personality", "country": "United States"},
    {"name": "Dwayne Johnson", "value": 395, "description": "Actor and wrestler", "country": "United States"},
    {"name": "Ariana Grande", "value": 380, "description": "Musician", "country": "United States"},
    {"name": "Kim Kardashian", "value": 364, "description": "Media personality and businesswoman",
     "country": "United States"},
    {"name": "Beyoncé", "value": 320, "description": "Musician", "country": "United States"},
    {"name": "Khloé Kardashian", "value": 310, "description": "Media personality", "country": "United States"},
    {"name": "Nike", "value": 305, "description": "Sportswear brand", "country": "United States"},
    {"name": "Justin Bieber", "value": 293, "description": "Musician", "country": "Canada"},
    {"name": "Taylor Swift", "value": 284, "description": "Musician", "country": "United States"},
    {"name": "National Geographic", "value": 283, "description": "Magazine and media channel",
     "country": "United States"},
    {"name": "Kendall Jenner", "value": 294, "description": "Model and media personality", "country": "United States"},
    {"name": "Virat Kohli", "value": 270, "description": "Cricketer", "country": "India"},
    {"name": "Jennifer Lopez", "value": 253, "description": "Musician and actress", "country": "United States"},
    {"name": "Nicki Minaj", "value": 229, "description": "Musician", "country": "Trinidad and Tobago"},
    {"name": "Neymar Jr", "value": 225, "description": "Footballer", "country": "Brazil"},
    {"name": "Miley Cyrus", "value": 215, "description": "Musician and actress", "country": "United States"},
    {"name": "Katy Perry", "value": 205, "description": "Musician", "country": "United States"},
    {"name": "Zendaya", "value": 185, "description": "Actress and singer", "country": "United States"},
    {"name": "Kevin Hart", "value": 180, "description": "Comedian and actor", "country": "United States"},
    {"name": "Cardi B", "value": 165, "description": "Musician", "country": "United States"},
    {"name": "LeBron James", "value": 160, "description": "Basketball player", "country": "United States"},
    {"name": "Rihanna", "value": 152, "description": "Musician and businesswoman", "country": "Barbados"},
    {"name": "Real Madrid CF", "value": 151, "description": "Football club", "country": "Spain"},
    {"name": "FC Barcelona", "value": 126, "description": "Football club", "country": "Spain"},
    {"name": "Billie Eilish", "value": 110, "description": "Musician", "country": "United States"},
    {"name": "NASA", "value": 97, "description": "Space agency", "country": "United States"},
    {"name": "UEFA Champions League", "value": 115, "description": "Football competition", "country": "Europe"},
    {"name": "Snoop Dogg", "value": 85, "description": "Musician", "country": "United States"},
    {"name": "Drake", "value": 145, "description": "Musician", "canada": "Canada"},
    {"name": "Shakira", "value": 90, "description": "Musician", "country": "Colombia"},
    {"name": "Chris Brown", "value": 143, "description": "Musician", "country": "United States"},
    {"name": "David Beckham", "value": 88, "description": "Former footballer", "country": "United Kingdom"},
    {"name": "Dua Lipa", "value": 89, "description": "Musician", "country": "United Kingdom"}
]

logo = """
    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ /_/_/\__, /_/ /_/\___/_/     
        /____/                   
 _      ____                          
| |    / __ \_      _____  _____      
| |   / / / / | /| / / _ \/ ___/      
| |__/ /_/ /| |/ |/ /  __/ /          
|_____\____/|__/|__/\___/_/           
"""

vs = """
 ___  __  ___ 
 \  \/ / / __|
  \   /  \__ \\
   \_/   |___/
"""


def formated_data(account):
    return f"{account['name']}, a {account['description']}, from {account['country']}"


def check_answer(a_followers, b_followers, ans):
    if a_followers > b_followers:
        return ans == "a"
    else:
        return ans == "b"


account_a = random.choice(game_data)
account_b = random.choice(game_data)

game_finished = True
print(logo)
print("Welcome to the Higher Lower Game! 🎮")
print("---------------------------------------")
score = 0

while game_finished:
    # Ensure account_a and account_b are never identical
    while account_a == account_b:
        account_b = random.choice(game_data)

    a_account_followers = account_a["value"]
    b_account_followers = account_b["value"]

    print(f"\n🅰️  Compare A: {formated_data(account_a)}")
    print(vs)
    print(f"🅱️  Against B: {formated_data(account_b)}\n")

    user_choice = input("🤔 Who has more followers? Type 'A' or 'B': ").lower()

    # Clear terminal space to keep it clean for the next round
    print("\n" * 5)
    print("---------------------------------------")

    if check_answer(a_account_followers, b_account_followers, user_choice):
        score += 1
        account_a = account_b  # B becomes the next A
        print(f"✅ You're right! Current Score: ⭐ {score}")
    else:
        print(f"❌ Sorry, that's wrong. Final Score: 🏆 {score}")
        print("Thanks for playing! 👋")
        game_finished = False