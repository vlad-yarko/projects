# Виводить список всіх літер, які мають максимальну кількість у прізвищи у алфавітному порядку
surname = input().upper()
chars_in_surname = {char: surname.count(char) for char in set(surname)}
mx = max(chars_in_surname.values())
print(sorted([key for key, value in chars_in_surname.items() if value == mx]))


print(input().replace(' ', ''))


print(input()[::-1])
