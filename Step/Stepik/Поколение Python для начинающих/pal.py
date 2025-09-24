def is_palindrome(number):
    l = len(number)
    flag = True
    for i in range(len(number) // 2):
        if number[i] == number[l - 1]:
            l -= 1
        else:
            flag = False
            break
    return flag


if __name__ == '__main__':
    print(is_palindrome("12345678987454321"))
