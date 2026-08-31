import random
values={"Two":2,"Three":3,"Four":4,"Five":5,"Six":6,"Seven":7,"Eight":8,"Nine":9,"Ten":10,"Jack":10,"Queen":10,"King":10,"Ace":11}
suits=('Hearts','Diamonds','Spades','Clubs')
ranks=("Two","Three","Four","Five","Six","Seven","Eight","Nine","Ten","Jack","Queen","King","Ace")
playing=True
class card:
    def __init__(self,suit,rank):
        self.suit = suit
        self.rank = rank
    def __str__(self):
        return self.rank +" of "+ self.suit
class deck:
    def __init__(self):
        self.deck =[]
        for suit in suits:
            for rank in ranks:
                self.deck.append(card(suit,rank))
    def __str__(self):
        deck_comp=''
        for card in self.deck:
            deck_comp += '\n'+card.__str__()
        return 'The deck has: '+ deck_comp
    def shuffle(self):
        random.shuffle(self.deck)
    def deal(self):
        single_card= self.deck.pop()
        return single_card
class hand:
    def __init__(self):
        self.cards=[]
        self.value=0
        self.aces=0
    def add_cards(self,card):
        self.cards.append(card)
        self.value += values[card.rank]
        if card.rank =='Ace':
            self.aces += 1
        self.adjust_for_aces()
    def adjust_for_aces(self):
        while self.value > 21 and self.aces:
            self.value -=10
            self.aces -=1
class chips:
    def __init__(self):
        self.total=1000
        self.bet=0
    def win_bet(self):
        self.total += self.bet
    def lose_bet(self):
        self.total -= self.bet
def take_bet(chips):
    while True:
        try:
            chips.bet= int(input('How many chips would u like to bet? '))
        except:
            print('Sorry, please enter an integer!')
        else:
            if chips.bet > chips.total:
                print("Sorry, insuffient funds to place bet! You have: {}".format(chips.total))
            else:
                break
def hit(deck, hand):
    single_card=deck.deal()
    hand.add_cards(single_card)
    hand.adjust_for_aces()
def hit_or_stand(deck,hand):
    global playing
    while True:
        x=input('Hit or stand? Enter h or s ')
        if x[0].lower()=='h':
            hit(deck,hand)
        elif x[0].lower()=='s':
            print("Player stands, Dealer's turn")
            playing=False
        else:
            print("Sorry, I didn't get it, Please enter h or s only!")
            continue
        break
def show_some(player,dealer):
    print("\n Dealer's hand: ")
    print('First card hidden!')
    print(dealer.cards[1])
    print("\n Player's hand: ")
    for card in player.cards:
        print(card)
def show_all(player,dealer):
    print("\n Dealer's hand: ")
    for card in dealer.cards:
        print(card)
    print(f"Value of dealer's hand is: {dealer.value}")
    print("\n Player's hand: ")
    for card in player.cards:
        print(card)
    print(f"Value of player's hand is: {player.value}")
def player_bust(player,dealer,chips):
    print("BUST PLAYER!")
    chips.lose_bet()
def player_wins(player,dealer,chips):
    print("PLAYER WINS!!")
    chips.win_bet()
def dealer_busts(player,dealer,chips):
    print("PLAYER WINS!, DEALER BUST")
    chips.win_bet()
def dealer_wins(player,dealer,chips):
    print("DEALER WINS!")
    chips.lose_bet()
def push(player,dealer):
    print('DEALER AND PLAYER TIE!, PUSH')
player_chips=chips()
while True:
    print('WELCOME TO BLACKJACK')
    Deck = deck()
    Deck.shuffle()
    player_hand=hand()
    player_hand.add_cards(Deck.deal())
    player_hand.add_cards(Deck.deal())
    dealer_hand=hand()
    dealer_hand.add_cards(Deck.deal())
    dealer_hand.add_cards(Deck.deal())
    take_bet(player_chips)
    show_some(player_hand,dealer_hand)
    while playing:
        hit_or_stand(Deck,player_hand)
        show_some(player_hand,dealer_hand)
        if player_hand.value>21:
            player_bust(player_hand,dealer_hand,player_chips)
            break
        if player_hand.value<=21:
            while dealer_hand.value<=17:
                hit(Deck,dealer_hand)
            show_all(player_hand,dealer_hand)
        if dealer_hand.value>21:
            dealer_busts(player_hand,dealer_hand,player_chips)
        elif dealer_hand.value>player_hand.value:
            dealer_wins(player_hand,dealer_hand,player_chips)
        elif dealer_hand.value<player_hand.value:
            player_wins(player_hand,dealer_hand,player_chips)
        else:
            push(player_hand,dealer_hand)
    print(f"\n Player's total chips are at: {player_chips.total}")
    new_game= input("Wanna play again? y/n")
    if new_game[0].lower()=='y':
        playing=True
        continue
    else:
        print('Thank you from playing!')
        break