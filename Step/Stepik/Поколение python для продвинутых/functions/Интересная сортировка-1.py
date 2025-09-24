def my_sort(number):
    return sum(list(map(int, list(number))))


numbers = input().split()

numbers.sort(key=my_sort)

print(*numbers)
