text = input().split()
lst = [[text[0]]]
symbols = ''
for i in range(1, len(text)):
    if text[i] in lst[-1]:
        lst[-1].append(text[i])
    else:
        lst.append(list(text[i]))
print(lst)

    