# Завдання 1

students = {'P': 5, 'K': 3, 'L': 4, 'J': 5, 'O': 1}
good_students = {key: value for key, value in students.items() if value > 3}

# Завдання 2

weather = {'Kyiv': 20, 'Kharkiv': 15, 'Mykolaiv': 17}
print(sum(weather.values()) / len(weather.values()))
