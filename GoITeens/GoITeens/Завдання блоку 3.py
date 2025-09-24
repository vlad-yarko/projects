Y, X = int(input("Y: ")), int(input("X: "))

n1 = "Перша чверть"
n2 = "Друга чверть"
n3 = "Третя чверть"
n4 = "Четверта чверть"

if Y == 0 or X == 0:
    print("Точка лежить на осі")
elif Y > 0 and X > 0:
    print(n1)
elif Y > 0 and X < 0:
    print(n2)
elif Y < 0 and X < 0:
    print(n3)
else:
    print(n4)
    