char = "a"
lst = []
for i in range(1, 27):
    lst.append(char * i)
    char = chr(ord(char) + 1)
print(lst)