from random import randint

# Перше завдання
print(max(input().split(), key=len))


# Друге завдання (нормальне)

first_set = set()
second_set = set()
for i in range(20):
    first_set.add(randint(1, 21))
    second_set.add(randint(1, 21))
numbers_in_all_sets = first_set.intersection(second_set)
numbers_in_all_sets = sorted(numbers_in_all_sets)
print(numbers_in_all_sets)


# Друге завдання (страшне)
print(sorted(set(randint(1, 21) for i in range(20)) & set(randint(1, 21) for j in range(20))))
