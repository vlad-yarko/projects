n = int(input())
comments = ""
for i in range(n):
    x = input()
    if x.isspace() or x == "":
        comments += f"{i}: COMMENT SHOULD BE DELETED" + "\n"
    else:
        comments += f"{i}: {x}" + "\n"
print(comments)