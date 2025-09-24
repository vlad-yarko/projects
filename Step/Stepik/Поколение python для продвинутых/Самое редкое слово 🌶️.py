all_words = [word.strip(".,!?:;-,").lower() for word in input().split()]
lst_of_rare = []
min_counter = min(all_words.count(i) for i in all_words)
for word in all_words:
    if min_counter == all_words.count(word):
        lst_of_rare.append(word)
print(min(lst_of_rare))