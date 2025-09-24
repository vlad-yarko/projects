s = {'write': 'W', 'read': 'R','execute': 'X'}
all_files = {}
request_files = {}
lst_of_access = []
for i in range(int(input())):
    x = input().split()
    all_files[x[0]] = set(x[1:])
for j in range(int(input())):
    x = input().split()
    t_do = set()
    for k in x[:-1]:
        t_do.add(s[k])
    if set(t_do).issubset(all_files[x[-1]]):
        lst_of_access.append('OK')
    else:
        lst_of_access.append('Access denied')
print('\n'.join(lst_of_access))