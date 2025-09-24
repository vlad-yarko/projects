def my_sort(number):
    return sum(list(map(int, list(str(number)))))


numbers = list(map(int, input().split()))
numbers.sort()

numbers.sort(key=my_sort)

print(*numbers)
