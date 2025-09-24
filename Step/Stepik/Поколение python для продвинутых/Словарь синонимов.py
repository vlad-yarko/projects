n = int(input())
re = {}
for i in range(n):
    words = input().split()
    re.update(dict([words]))
word = input()
re_reversed = {value: key for key, value in re.items()}
print(re.get(word, re_reversed.get(word)))