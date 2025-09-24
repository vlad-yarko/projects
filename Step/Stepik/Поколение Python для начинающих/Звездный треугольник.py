def draw_triangle(fill, base):
    print(*[fill * i for i in range(1, base // 2 + 1)], sep="\n")
    print("\n".join(fill * j for j in range(base // 2 + 1, 0, -1)))


fill = input()
base = int(input())

draw_triangle(fill, base)