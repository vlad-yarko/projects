n1 = int(input())
n2 = int(input())
sign = input()

def calculate():
    if sign == "+":
        return n1 + n2
    elif sign == "*":
        return n1 * n2
    elif sign == "-":
        return n1 - n2
    elif sign == "/":
        if n2 == 0:
            return "На ноль делить нельзя!"
        else:
            return n1 / n2
    else:
        return "Неверная операция"

print(calculate())
