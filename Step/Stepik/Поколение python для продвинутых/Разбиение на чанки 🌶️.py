text = input().split()
n = int(input())
lst = []
counter = 0
while counter <= len(text) - 1:
    disposal_lst = []
    for j in range(1, n + 1):
        try:
            disposal_lst.append(text[counter])
        except IndexError:
            break
        counter += 1
    lst.append(disposal_lst)

print(lst)