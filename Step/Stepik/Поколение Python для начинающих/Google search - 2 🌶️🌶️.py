lst = [input() for i in range(int(input()))]
lst2 = [input() for j in range(int(input()))]
lst3 = []
for element in lst:
    flag = True
    for element2 in lst2:
        if element2.lower() in element.lower():
            pass
        else:
            flag = False
            break

    if flag:
        lst3.append(element)


print(*lst3, sep="\n")







