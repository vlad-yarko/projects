def evaluate(coefficients, x):
    all_coefficients = list(map(int, coefficients.split()))
    degree = len(all_coefficients) - 1
    multiple_dick = 0
    for num in all_coefficients:
        multiple_dick += num * x ** degree
        degree -= 1
    return multiple_dick


print(evaluate(input(), int(input())))