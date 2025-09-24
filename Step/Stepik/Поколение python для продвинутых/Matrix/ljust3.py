def ljust_3_square(mtr, r_and_c):
    for i in range(r_and_c):
        for j in range(r_and_c):
            print(str(mtr[i][j]).ljust(3), end=' ')
        print()


def ljust_3_rectengular(mtr, r, c):
    for i in range(r):
        for j in range(c):
            print(str(mtr[i][j]).ljust(3), end=' ')
        print()