print(*(lst := [int(input()) for _ in range(int(input()))]), sep="\n")
print()
print(*[element ** 2 + 2 * element + 1 for element in lst], sep="\n")

#not my cod

numbers = [int(input()) for _ in range(int(input()))]
print(*numbers, '',*[(x + 1) ** 2 for x in numbers], sep='\n')