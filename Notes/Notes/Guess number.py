import random


def j(func):
    def wrapper():
        print("Hello lil bro!")
        print("You have to guess the number in this game")
        print(f"There are six difficulties {Difficulty}")
        print("For these levels your lifes are 15, 10, 8, 5, 3, 1 lifes")
        print("There are limits -1 and 100")
        print("Good luck")
        print()
        func()

    return wrapper

Difficulty = ("very easy", "easy", "medium", "hard", "super hard", "monster")
count = 0

@j
def diff():
    global count
    state = True
    while state:
        life = input("Enter your difficulty: ")
        if life == "very easy":
            count = 15
            state = False
        elif life == "easy":
            count = 10
            state = False
        elif life == "medium":
            count = 8
            state = False
        elif life == "hard":
            count = 5
            state = False
        elif life == "super hard":
            count = 3
            state = False
        elif life == "monster":
            count = 1
            state = False
        else:
            print(f"There is no {life} difficulty. Please choose another one")



def guess(hints):
    global count
    n = random.choice(range(0, 100))
    State = True
    positive_limite = 100
    negative_limite = -1
    while State:
        x = int(input("Enter a number: "))
        if x == n:
            print(f"You quessed, the numbers is: {n}")
            print(f"Remain {count} lifes")
            State = False
            print()
            print("You win")
        elif x <= negative_limite or x >= positive_limite:
            count -= 1
            print(f"Bro, I have said that limits are {negative_limite} and {positive_limite}, {count} lifes")
        elif x < n or x > n:
            count -= 1
            print(f"You loose round, you have {count} lifes")
            if hp:
                difference = n - x
                difference1 = x - n
                if difference >= 75:
                    print("Very cold")
                elif difference >= 50:
                    print("Cold")
                elif difference >= 25:
                    print("Warm")
                elif difference >= 1:
                    print("Hot")
                elif difference > -25:
                    print("Hot")
                elif difference > -50:
                    print("Warm")
                elif difference > -75:
                    print("Cold")
                elif difference <= -75:
                    print("Very cold")
        if count == 0:
            State = False
            print("Game over")
            print(f"Your number was {n}")






diff()
h = input("Do you wanna some hints: ")
hp = h == "yes"
guess(hp)