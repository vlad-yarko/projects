n1 = int(input())
n2 = int(input())
re = int(input())

for i in range(1, 15):
    a1 = i + n1
    a2 = i + n2
    if a1 + a2 == re:
        print(f"Низ {i}", f"Лево {a1}", f"Право {a2}")
        break
