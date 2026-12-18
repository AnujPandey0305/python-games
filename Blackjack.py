import random

# Card Deck Setup

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
values = {str(i): i for i in range(2,11)}
values.update({"Jack" : 10, "Queen" : 10, "King" : 10, "Ace" : 11}) 

class Deck:
    def __init__(self):
        self.cards = []

        for rank in ranks:
            for suit in suits:
                self.cards.append((rank, suit))

        random.shuffle(self.cards)

    def deal_card(self): 
        if self.cards:
            return self.cards.pop()
        else:
            return None

# Player Class

class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.score = 0
        self.folded = False

    def calculate_score(self):

        self.score = 0
        aces = 0

        for card, _ in self.hand:
            self.score += values[card]

            if card == "Ace":
                aces += 1

        while self.score > 21 and aces > 0:
            self.score -= 10
            aces -= 1

    def show_hand(self):

        hand_str = ", ".join(f"{rank} of {suit}" for rank, suit in self.hand)
        print(f"{self.name}'s hand: {hand_str} (Score: {self.score})")


# Playing the game 

def play_blackjack():
    print("Welcome to Blackjack!")
    deck = Deck()

    num_players = int(input("Enter number of players (1-7): "))
    players = []
    for i in range(num_players):
        player_name = f"Player {i + 1}"
        players.append(Player(player_name))
    dealer = Player("Dealer")

    for player in players + [dealer]:
        player.hand.append(deck.deal_card())
        player.hand.append(deck.deal_card())
        player.calculate_score()

    # All Players Moves 
    for player in players:

        while True:

            if player.score > 21:
                print(f"{player.name} lost with a score of {player.score}")
                break

            player.show_hand()
            action = input(f"{player.name}, choose an action: Hit (H), Stay (S), Fold (F) ").strip().upper()

            if action == "H":
                new_card = deck.deal_card()
                player.hand.append(new_card)
                player.calculate_score()
                print(f"{player.name} hits and draws {new_card[0]} of {new_card[1]}")

            elif action == "S":
                print(f"{player.name} stays with a score of {player.score}")
                break

            elif action == "F":
                player.folded = True
                print(f"{player.name} folds.")
                break

            else:
                print("Invalid choice, Please enter H, S or F.")

    # Dealer's Turn
    print("\nDealer's turn...")
    dealer.show_hand()
    while dealer.score < 17:
        print("Dealer hits.")
        dealer.hand.append(deck.deal_card())
        dealer.calculate_score()

    if dealer.score > 21:
        print("Dealer is out!")
    else:
        dealer.show_hand()

    # Determine Winners
    for player in players:
        if player.folded:
            print(f"{player.name} folded.")
        elif player.score > 21:
            print(f"{player.name} busted!")
        elif dealer.score > 21 or player.score > dealer.score:
            print(f"Congrats {player.name}, you won!")
        elif player.score == dealer.score:
            print(f"{player.name} tied with the dealer.")
        else:
            print(f"{player.name} lost to the dealer.")

        

if __name__ == "__main__":
    play_blackjack()
