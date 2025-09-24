def is_password_good(password):
    counter1 = 0
    counter2 = 0
    counter3 = 0
    if len(password) >= 8:
        for i in password:
            if 'a' <= i <= 'z':
                counter1 += 1
            if 'A' <= i <= 'Z':
                counter2 += 1
            if i.isdigit():
                counter3 += 1
        if counter1 > 0 and counter2 > 0 and counter3 > 0:
            return True
    return False


n = input()
print(is_password_good(n))
