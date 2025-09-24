d = {
    1: "I love you",
    2: "a little",
    3: "a lot",
    4: "passionately",
    5: "madly",
    6: "not at all",
}

def petal(petals):
    x = 0
    phrase = ""
    while True:
        for key in d:
            x += 1
            print(d[key])
            if x == petals:
                phrase = d[key]
                break
        if x == petals:
            break
    return f"Last petal is '{phrase}'"

print(petal(3))