from Deck import Deck

deck_of_cards = Deck()


# 1. figure out method to generate a 52 card deck
# 2. shuffle deck
# 3. Deal 5 card hand (using draw on the Deck class)
# 4. Eval and return hand's ranking
# 5. Define a dict of hand rankings, and then an array where the larger index of two hands is the winner


# players can draw from a deck, top card from dek and add to hand
# adds to player hand

# hand ranking array
hand_ranks = [
    "Royal Flush",
    "Straight Flush",
    "Four of a Kind",
    "Full House",
    "Flush",
    "Straight",
    "Three of a Kind",
    "Two Pair",
    "One Pair",
    "High Card",
]
# hand ranking - literal ranking
hand_rankings = {10-i: rank for i, rank in enumerate(hand_ranks)}


class Person:
    def __init__(self):
        self.hand = []
        self.hand_priority = 0
        self.hand_ranking = ""
        self.values = []

    def draw(self, num):
        if not num or num > 5:
            return
        if not deck_of_cards.draw_pile:
            deck_of_cards.re_shuffle()
        for _ in range(num):
            card = deck_of_cards.draw_pile.pop(0)
            self.hand.append(card)
            self.values.append(card.value)
        return

    def discard(self, num):
        if not self.hand or not num:
            return
        for _ in range(num):
            if len(self.hand) == 0:
                break
            card = self.hand.pop()
            deck_of_cards.discard_pile.append(card)


def evaluate_hand(Person):
    if len(Person.hand) < 5:
        print("You need to draw 5 cards!")
        return
    rank_dict = {}
    suit_dict = {}
    for card in Person.hand:
        rank_dict[card.rank] = rank_dict.get(card.rank, 0) + 1
        suit_dict[card.suit] = suit_dict.get(card.suit, 0) + 1

    # counts and values for later checks

    # descending order of rank occurrences
    rank_counts = sorted(rank_dict.values(), reverse=True)
    # sort current hand values in ascending order
    values = sorted([card.value for card in Person.hand])
    # checking for flush - 5 cards in same suit
    is_flush = 5 in suit_dict.values()
    # check if straight - 5 descending cards
    is_straight = values == list(range(values[0], values[0] + 5))

    # dict would just have ranking and values
    eval_ranking = 1
    # Flush: 5 in the same suit
    # Straight: 5 cards in sequential order

    # royal flush: A->K->Q->J->10
    # royal is a straight flush i.e 5 cards in same suit ascending with the above
    if is_flush and is_straight and values[0] == 10:
        eval_ranking = 10
    # straight flush
    if is_flush and is_straight and not values[0] != 10:
        eval_ranking = 9
    # four of a kind
    if 4 in rank_counts:
        eval_ranking = 8
    # full house
    if rank_counts == [3, 2]:
        eval_ranking = 7
    # flush
    if is_flush:
        eval_ranking = 6
    # straight
    if is_straight:
        eval_ranking = 5
    # 3 of a kind
    if 3 in rank_counts:
        eval_ranking = 4
    # two pair
    if rank_counts == [2, 2, 1]:
        eval_ranking = 3
    # one pair
    if 2 in rank_counts:
        eval_ranking = 2

    Person.hand_priority = eval_ranking
    Person.hand_ranking = hand_rankings[eval_ranking]

    return


deck_of_cards.shuffle()

Person1 = Person()
Person1.draw(5)
Person2 = Person()
Person2.draw(5)

evaluate_hand(Person1)
evaluate_hand(Person2)


def compare_hands(User1, User2):
    evaluation = ""

    User1_PR = User1.hand_priority
    User2_PR = User2.hand_priority
    User1_HR = User1.hand_ranking
    User2_HR = User2.hand_ranking

    if User1_PR > User2_PR:
        evaluation = "User 1 wins"
        print(f"User1 : {User1_PR, User1_HR} > User2 : {User2_PR, User2_HR}")
    elif User1_PR < User2_PR:
        evaluation = "User 2 wins"
        print(f"User1 : {User1_PR, User1_HR} > User2 : {User2_PR, User2_HR}")
    else:
        # handle ties
        print("Hand Rank Tie")
        User1_max = max(User1.values)
        User2_max = max(User2.values)
        if User1_max > User2_max:
            evaluation = "User 1 wins"
            print(f"User1 : {User1_max} > User2 : {User2_max}")
        else:
            evaluation = "User 2 wins"
            print(f"User2 : {User2_max} > User1 : {User1_max}")

    return evaluation


print("\n")
print("Person 1 Hand:")
for card in Person1.hand:
    print(card.rank, card.suit)
print("\n")
print("Person 2 Hand:")
for card in Person2.hand:
    print(card.rank, card.suit)
print("\n")

print(compare_hands(Person1, Person2))
Person1.discard(5)
Person2.discard(5)

if len(deck_of_cards.draw_pile) >= 10:
    deck_of_cards.shuffle()
else:
    for card in deck_of_cards:
        card = deck_of_cards.pop()
        deck_of_cards.discard_pile.append(card)
    deck_of_cards.re_shuffle()
