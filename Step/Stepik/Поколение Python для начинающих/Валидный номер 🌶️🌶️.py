a = input()
if (a[0] == '7' and
    a[1] == '-' and
    a[2:5].isdigit() and
    a[5] == '-' and
    a[6:9].isdigit() and
    a[9] == '-' and
    a[10:14].isdigit() and
    len(a)) == 14 or (
        a[0:3].isdigit() and
        a[3] == '-' and
        a[4:7].isdigit() and
        a[7] == '-' and
        a[8:12].isdigit() and
        len(a) == 12):
    print("YES")
else:
    print("NO")
