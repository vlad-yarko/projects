x = int(input())

def some():
    count = 0
    current = x
    while count <= 4:
        print(current, end="")
        if count < 4:
            print("---", end="")
        current += x
        count += 1
some()
