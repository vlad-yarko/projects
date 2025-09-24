min_word = ""
max_word = ""
counter = 0
while counter < 4:
    counter += 1
    x = input()
    if x != "КОНЕЦ":
        if x > max_word:
            max_word = x
        if x < min_word or min_word == "":
            min_word = x
    else:
        break

magik_word = (ord(min_word[-1]) * ord(max_word[-1])) ** 2
print(magik_word)
