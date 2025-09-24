n = int(input())
all_users = {}
for i in range(n):
    buying = input().split()
    all_users.setdefault(buying[0], {})
    all_users[buying[0]][buying[1]] = all_users[buying[0]].get(buying[1], 0) + int(buying[2])

for i in sorted(all_users):
    print(f"{i}:")
    for k in sorted(all_users[i]):
        print(f"{k} {all_users[i][k]}")
