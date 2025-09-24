all_words = [word.strip(".,!?:;-,").lower() for word in input().split()]
re = {}
for i in set(all_words):
    re[i] = re.get(i, all_words.count(i))
print(min([k for k in re if re[k] == min(re.values())]))
