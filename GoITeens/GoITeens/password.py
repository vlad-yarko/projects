from random import choice

easy = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
medium = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
hard = list("0123456789abcdefghijklmnopqrstuvwxyz!@#$%^&*()-_=+[]{}|;:',.<>/ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
difficulties = ('easy', 'medium', 'hard')


def password():
    ps = ""
    try:
        ln = int(input("What len of password do you want"))
    except ValueError:
        ln = int(input("Incorect len, try again"))
    difficulty = input("What difficulty of your password do you want")
    if difficulty not in difficulties:
        difficulty = input("What difficulty of your password do you want")
    if difficulty == "easy":
        for i in range(ln + 1):
            ps += choice(easy)
    elif difficulty == "medium":
        for j in range(ln + 1):
            ps += choice(medium)
    else:
        for k in range(ln + 1):
            ps += choice(hard)
    return ps


print(password())