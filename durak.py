# durak.py

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from random import Random
from typing import List, Optional

class Suit (str, Enum):
    CLUBS = "C"
    DIAMONDS = "D"
    HEARTS = "H"
    SPADES = "S"

class Rank (int, Enum):
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13
    ACE = 14

@dataclass(frozen = True)
class Card:
    # a standard playing card for durak (36 cards, 7...A)

    rank: Rank
    suit: Suit
    
    def __str__(self) -> str:
        rank_str = {
            Rank.SEVEN: "7",
            Rank.EIGHT: "8",
            Rank.NINE: "9",
            Rank.TEN: "10",
            Rank.JACK: "J",
            Rank.QUEEN: "Q",
            Rank.KING: "K",
            Rank.ACE: "A"
        }[self.rank]
        return f"{rank_str}{self.suit.value}"
    
@dataclass
class GameState:
    # minimal initial durak game state
    # [0] is the "top" of the deck
    # trump_card is visible to both players and is the last card in the deck

    deck: List[Card]
    player_hand: List[Card]
    ai_hand: List[Card]
    trump_card: Card
    trump_suit: Suit

    def build_durak_deck() -> List[Card]:
        # build an unshuffled 36-card durak deck

        return [Card(rank = r, suit = s) for s in Suit for r in Rank]
    
    def init_game_state(seed: Optional[int] = None) -> GameState:
        # initialize a new game state with shuffled deck, dealt hands, and determined trump card

        rng = Random(seed)
        deck = GameState.build_durak_deck()
        rng.shuffle(deck)

        # deal from the "top"

        player_hand = deck[:6]
        ai_hand = deck[6:12]
        deck = deck[12:]

        if not deck:
            raise ValueError("Deck unexpectedly empty after dealing hands")
        
        # next card off the top

        trump_card = deck.pop(0)

        # put it at the bottom

        deck.append(trump_card)
        trump_suit = trump_card.suit

        return GameState(
            deck = deck,
            player_hand = player_hand,
            ai_hand = ai_hand,
            trump_card = trump_card,
            trump_suit = trump_suit
        )
    
if __name__ == "__main__":
    # example usage

    game_state = GameState.init_game_state(seed = 42)
    print("Trump card:", game_state.trump_card)
    print("Player hand:", ", ".join(str(card) for card in game_state.player_hand))
    print("AI hand:", ", ".join(str(card) for card in game_state.ai_hand))