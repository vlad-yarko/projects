year = int(input())

def zero():
    return "YES" if year % 100 == 0 else "NO"

print(zero())