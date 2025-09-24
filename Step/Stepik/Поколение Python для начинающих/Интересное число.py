n = int(input())
thousands = n // 100 % 10
tents = n // 10 % 10
units = n // 1 % 10
numbers = (thousands, tents, units)
print("Число интересное" if max(numbers) - min(numbers) == sum(numbers) - (max(numbers) + min(numbers)) else "Число неинтересное")
