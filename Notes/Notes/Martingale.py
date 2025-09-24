import random

HEADS = ("Heads")
TAILS = ("Tails")
COIN_VALUES = (HEADS, TAILS)

def flip_coins():
    return random.choice(COIN_VALUES)

def play_martingale(*, min_bet: int, max_bet: int, starting_funds: int) -> int:
    steps_to_loose = 0
    current_founds = starting_funds
    current_bet = min_bet

    while current_founds > 0:
        print("===================")
        steps_to_loose += 1
        current_founds -= current_bet
        print(f"{current_founds=}, {current_bet=}")
        flipped_coin_value = flip_coins()
        if flipped_coin_value == HEADS:
            win = current_bet * 2
            print(f"{win}")
            current_bet = min_bet
            current_founds += win
        else:
            print("loose")
            current_bet *= 2
            if current_bet > max_bet:
                current_bet = min_bet
            if current_bet > current_founds:
                current_bet  = current_founds

    return steps_to_loose


print(play_martingale(starting_funds=150, min_bet=10000, max_bet=1000))



