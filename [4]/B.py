import random
import sys
from typing import TypedDict


class Player(TypedDict):
    color: str
    cards: list[int]


class GameState(TypedDict):
    players: list[Player]
    costs: list[int]
    card_deck: list[int]


def generate(n: int) -> GameState:
    cards = list(range(1, 42 + 1))
    colors = ["blue", "green", "red", "yellow"]
    random.shuffle(cards)
    colors = random.sample(colors, n)
    per_player = {2: 8, 3: 7, 4: 6}[n]
    cost = {
        0: random.randint(10, 25),
        1: random.randint(25, 50),
        2: random.randint(50, 100),
        3: random.randint(100, 200),
    }
    players: list[Player] = []
    costs: list[int] = []
    p = 0

    for i in range(n):
        players.append({"color": colors[i], "cards": cards[p : p + per_player]})
        p += per_player
        costs.append(cost[i])
    card_deck = cards[p:]

    return {"players": players, "costs": costs, "card_deck": card_deck}


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
