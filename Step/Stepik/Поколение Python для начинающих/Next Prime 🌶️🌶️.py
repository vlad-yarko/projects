def is_prime(number):
    for i in range(number + 1, 2 ** 30):
        flag = True
        for j in range(2, i):
            if i % j == 0:
                flag = False
                continue
        if flag:
            return i


print(is_prime(int(input())))