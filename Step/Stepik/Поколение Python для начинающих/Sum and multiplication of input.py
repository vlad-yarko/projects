n = int(input())

def math(number):
    a = number // 100 % 10
    b = number // 10 % 10
    c = number // 1 % 10
    yep = f"Сумма цифр = {a + b + c}", f"Произведение цифр = {a * b * c}"
    yep = '\n'.join(yep)
    return yep

print(math(n))

n = int(input("Введіть число: "))

def math(number):
    digits = [int(d) for d in str(number)]  # Перетворюємо число на рядок і потім на список цифр
    digit_sum = sum(digits)  # Сума всіх цифр
    digit_product = 1
    for d in digits:
        digit_product *= d  # Добуток всіх цифр
    result = f"Сумма цифр = {digit_sum}", f"Произведение цифр = {digit_product}"
    return '\n'.join(result)

print(math(n))
