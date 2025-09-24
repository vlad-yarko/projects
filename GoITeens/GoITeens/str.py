a = input()
b = input()
re = []
if len(a) == len(b):
    for i in range(0, len(a), 2):
        re.append(a[i:i + 2])
        re.append(b[i:i + 2])

else:
    print("Incorrect input")

print(re)