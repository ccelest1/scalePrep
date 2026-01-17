# card (suit, value -> display)
# deck (cards -> draw_pile, discard_pile, draw, discard, shuffle)
import random

# creating a deck
Suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
Ranks = ["A", "K", "Q", "J"]
Ranks.extend([str(i) for i in range(10, 1, -1)])

# assigning all ranks a numerical value
RANK_VALUES = {rank: 14 - i for i, rank in enumerate(Ranks)}


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        self.value = RANK_VALUES[rank]


# define Deck, shuffle mechanics
class Deck:
    def __init__(self):
        self.draw_pile = [Card(rank, suit) for suit in Suits for rank in Ranks]
        self.discard_pile = []

    def shuffle(self):
        if self.draw_pile:
            shuffle_mechanic(self.draw_pile)
        else:
            self.re_shuffle()

    def re_shuffle(self):
        if not self.discard_pile:
            self.shuffle()
            return
        self.draw_pile = self.discard_pile[:]
        self.discard_pile = []
        self.shuffle()


def shuffle_mechanic(cards):
    for i in range(len(cards) - 1, 0, -1):
        j = random.randint(0, i)
        cards[i], cards[j] = cards[j], cards[i]
