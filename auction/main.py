print("Welcome to Auction")

bids = {}

def add_bidder(n, b_a):
    bids[n] = b_a

def declare_winner(b):
    highest_bidder = max(b, key=b.get)
    highest_amount = b[highest_bidder]
    print(f"The highest bidder is {highest_bidder} with amount RS:{highest_amount}")

bidding_finished = False

while not bidding_finished:
    name = input("Bidder Name: ").title()
    bid_amount = int(input("Bid Amount: "))
    add_bidder(name, bid_amount)

    option = input("Would you like to add another bidder? (y/n): ").lower()
    if option == "n" or option == "no":
        declare_winner(bids)
        bidding_finished = True
