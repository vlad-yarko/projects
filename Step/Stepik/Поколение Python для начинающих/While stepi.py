n = input()
state = True
words = ""
while state:
    if n == "КОНЕЦ" or n == "конец":
        state = False
    else:
        words += n + "\n"
    n = input()
print(words)


