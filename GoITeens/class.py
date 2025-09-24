first_list = []
second_list = []
x = input()
while x != "stop":
    first_list.append(x)
    try:
        if int(x) % 2 == 0:
            second_list.append(int(x))
    except ValueError:
        pass
    x = input()
print(first_list)
print(second_list)
