def summination(number):
    hop = 0
    for i in range(1, number + 1):
        hop += i
        print(f"{hop - i} + {i} = {hop}")
    return hop

print(summination(10))