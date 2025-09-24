# Задання про паліндром
print((lambda word: word == word[::-1])('123454321'))

# Завдання про максимальне значення в словнику
d = {'f': 1, 'h': 2, 'k': 2}
print(list(filter(lambda elem: d[elem] == max(d.values()), d)))


# Сумма двох матриць
def sum_of_two_matrices(m1, m2):
    return sum(map(lambda elem: sum(elem), m1)) + sum(map(lambda elem: sum(elem), m2))


print(sum_of_two_matrices([[1, 2], [3, 4]], [[5, 1, 1], [7, 1, 1]]))

# Всі ці завдання можна зробити в одну строку :-)

print((lambda word: word == word[::-1])('123454321'), list(filter(lambda elem: {'f': 1, 'h': 2, 'k': 2}[elem] == max({'f': 1, 'h': 2, 'k': 2}.values()), {'f': 1, 'h': 2, 'k': 2})), sum(map(lambda elem: sum(elem), [[1, 2], [3, 4]])) + sum(map(lambda elem: sum(elem), [[5, 1, 1], [7, 1, 1]])), sep='\n')