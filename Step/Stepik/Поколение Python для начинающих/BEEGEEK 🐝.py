def is_prime(number):
    if number <= 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True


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


def is_odd(num):
    if num % 2 == 0:
        return True
    else:
        return False


def is_valid_password(number):
    numbers = number.split(":")
    if len(numbers) == 3:
        if is_palindrome(numbers[0]) and is_prime(int(numbers[1])) and is_odd(int(numbers[2])):
            return True
        else:
            return False
    return False


n = input()
print(is_valid_password(n))


# def is_valid_password(password):
#     password = password.split(':')
#     a, b, c = password[0], int(password[1]), int(password[2])
#     if len(password) != 3 or a != a[::-1] or c % 2 != 0:
#         return False
#     for i in range(2, b):
#         if b % i == 0:
#             return False
#     return True
#
#
# psw = input()
# print(is_valid_password(psw))