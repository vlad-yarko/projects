total = 0
heavy = 0
word = ""
for i in range(4):
    total = 0
    x = input()
    for j in x:
        total += ord(j)
    if total > heavy:
        heavy = total
        word = x

print(word)
