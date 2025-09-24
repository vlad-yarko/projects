# Завдання 1

print(*set(input()))


# Завдання 2

# Нормальне
text = input().split()
words = []
for word in text:
    count_of_word = text.count(word) > 1
    if count_of_word:
        words.append(word)
print(sorted(set(words)))

# Не нормальне
text = input().split()
print(sorted(set([word for word in text if text.count(word) > 1])))


# Завдання 3

separator, text = input(), input()
print(text.split(separator))


# Завдання 4

print(input() + input())
