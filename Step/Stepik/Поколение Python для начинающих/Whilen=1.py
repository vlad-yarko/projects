while True:
    n = int(input())

    result = n
    i = 2
    count = 0
    counter = 0
    while count != 2:
        current_number = int(str(n) * i)
        i += 1
        count += 1
        counter += 1
        result += current_number
    print(result)





