array1 = [6, 0, 1, 10, 10]

def count_sum(numbers):
    numbers.remove(min(numbers))
    numbers.remove(max(numbers))
    return sum(numbers)

print(count_sum(array1))