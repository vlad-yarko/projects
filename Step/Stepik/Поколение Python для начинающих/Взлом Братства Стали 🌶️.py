# n = input()[1:]
# output = ""
# for i in range(int(n)):
#     x = input()
#     ind_of_comm = x.rfind("#")
#     if ind_of_comm == -1:
#         x1 = x.rstrip()
#     else:
#         x1 = x[:ind_of_comm].rstrip()
#     output += x1 + "\n"
# print(output)

lst = [input() for _ in range(int(input()[1:]))]
for i in lst:
    ind_of_comm = i.rfind("#")
    if ind_of_comm == -1:
        lst[lst.index(i)] = i.rstrip()
    else:
        lst[lst.index(i)] = i[:ind_of_comm].rstrip()
print("\n".join(lst))



# n = input().split('#')
# for i in range(int(n[1])):
#     print(input().split('#')[0].rstrip())