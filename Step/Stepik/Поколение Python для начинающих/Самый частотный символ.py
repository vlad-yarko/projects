n = input()
word = ""
char = ""
for i in range(len(n)):
    if i + 1 < len(n):
        if n[i] != n[i + 1]:
            word = ""
    if i + 1 < len(n):
        if n[i] == n[i + 1]:
            word += n[i]
    if len(word) + 1 > len(char):
        char = word
print(char[0])





s = input()

most_common = s[0]
for el in s:
    if s.count(el) >= s.count(most_common):
        most_common = el

print(most_common)
