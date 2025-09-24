n = int(input())
last_s = ""
last_t = ""
flag = "YES"
for i in range(n):
    x = input()
    surname = x[:x.find(" ")]
    title = x[x.find("«"):]
    if surname > last_s or title > last_t:
        last_s = surname
        last_t = title
    else:
        flag = "NO"
        break

print(flag)

