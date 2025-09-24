friends_and_numbers = {}
n = int(input())
for i in range(n):
    *number, friend = input().upper().split()
    if friend not in friends_and_numbers:
        friends_and_numbers[friend] = number
    else:
        friends_and_numbers[friend].extend(number)
numbers = []
m = int(input())
for j in range(m):
    name_of_friend = input().upper()
    numbers.append(friends_and_numbers.get(name_of_friend, ['абонент не найден']))
for i in numbers:
    print(*i)