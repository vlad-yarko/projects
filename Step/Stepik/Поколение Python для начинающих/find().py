n = input()
first = n.find("f")
second = n.find("f", n.find("f") + 1)
if first == -1:
    second = -2

print(second)