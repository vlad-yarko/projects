i = int(input())

def math(number):
    number_str = str(number)
    a = ("ДА" if int(number_str[0]) + int(number_str[3]) == int(number_str[1]) - int(number_str[2]) else "НЕТ")
    return a

print(math(i))
