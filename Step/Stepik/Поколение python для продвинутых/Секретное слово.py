hidden_word = input()
all_symbols = {int(key): value for i in range(int(input())) for value, key in [input().split(': ')]}
for i in hidden_word:
    if hidden_word.count(i) in all_symbols:
        hidden_word = hidden_word.replace(i, all_symbols[hidden_word.count(i)])
print(hidden_word)