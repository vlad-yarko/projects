def pascal(num):
    num = num - 1
    all_lst = [[1] * i for i in range(1, num + 2)]
    if num > 1:
        for i in range(2, len(all_lst)):
            for j in range(1, len(all_lst[i]) - 1):
                all_lst[i][j] = all_lst[i - 1][j - 1] + all_lst[i - 1][j]
    for i in all_lst:
        print(*i)


pascal(int(input()))