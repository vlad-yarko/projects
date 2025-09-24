a = int(input())
b = int(input())
c = int(input())
d = int(input())

answer1 = ""
answer2 = ""



if (a + b) % 2 == 0:
    answer1 = "white"
else:
    answer1 = "black"
if (c + d) % 2 == 0:
    answer2 = "white"
else:
    answer2 = "black"


def chess():
    if (answer1 == "white" and answer2 == "white") or (answer1 == "black" and answer2 == "black"):
        return "YES"
    else:
        return "NO"

print(chess())