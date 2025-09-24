
import random

popa = ('scissors', 'rock', 'well', 'paper')

def umpik(func):
    def wrapper(*args, **kwargs):
        print("Hello, lil bro")
        print("This is game of your childhood")
        print("I'm not gonna explain rules, you know them")
        print("For quit just print 'quit'")
        print("Good game!")
        print("                                                                        ")
        func(*args, **kwargs)
        print("                                                                        ")
        print("Good game")
    return wrapper

@umpik
def u_ze_fa(name, max_count):
    my_count = 0
    bot_count = 0
    count = (my_count, bot_count)
    state = True
    while state == True:
        i = input("(You) 1, 2, 3... ")
        bot = random.choice(popa)
        print(f"({name}) 1, 2, 3... {bot}")
        if i == 'scissors' and bot == 'paper':
            my_count += 1
            print(f"You win round, your score: {my_count}", f"{name} score: {bot_count}", sep=' and ')

        elif i == 'rock' and bot == 'scissors':
            my_count += 1
            print(f"You win round, your score: {my_count}", f"{name} score: {bot_count}", sep=' and ')

        elif i == 'well' and (bot == 'scissors' or bot == 'rock'):
            my_count += 1
            print(f"You win round, your score: {my_count}", f"{name} score: {bot_count}", sep=' and ')

        elif i == 'paper' and (bot == 'rock' or bot == 'well'):
            my_count += 1
            print(f"You win round, your score: {my_count}", f"{name} score: {bot_count}", sep=' and ')

        elif i == 'scissors' and bot == 'scissors':
            print("Draw")
        elif i == 'rock' and bot == 'rock':
            print("Draw")
        elif i == 'well' and bot == 'well':
            print("Draw")
        elif i == 'paper' and bot == 'paper':
            print("Draw")
        elif i == 'quit':
            state = False

        elif i not in popa:
            print(f"{i} is invalid")
        else:
            bot_count += 1
            print(f"You loose round, your score: {my_count}", f"{name} score: {bot_count}", sep=' and ')
        if my_count == max_count:
            state = False
            print("You win game")
        elif bot_count == max_count:
            state = False
            print("You loose game")

    return count


u_ze_fa("Piter", 5)
