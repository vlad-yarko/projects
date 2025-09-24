all_words = input().split()
re = {}
correct_words = []
for word in all_words:
    re[word] = re.get(word, -1) + 1
    correct_words.append((word + '_' + str(re[word]) if re[word] != 0 else word))
print(*correct_words)