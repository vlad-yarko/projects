n = int(input())
x = input()
string = ""

for i in x:
    sh = ord(i) - n
    if sh < 97:
        sh += 26
    string += chr(sh)


print(string)