str_1 = "будинок"
str_2 = "будівля"

substring1 = ""
substring2 = ""

list_of_substring = []

for i in range(len(str_1)):
    substring1 = str_1[i]
    substring2 = str_2[i]

    for j in range(i + 1, len(str_1)):
        substring1 += str_1[j]
        substring2 += str_2[j]

        if substring1 == substring2:
            list_of_substring.append(substring1)
        else:
            continue

print(list_of_substring)