d = {
    1: "AEILNORSTU",
    2: "DG",
    3: "BCMP",
    4: "FHVWY",
    5: "K",
    8: "JX",
    10: "QZ"
}
word = input()
all_lst = []
for char in word:
    for key, value in d.items():
        if char in value:
            all_lst.append(key)
            break
print(sum(all_lst))