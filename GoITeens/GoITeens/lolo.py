import matplotlib.pyplot as plt
import numpy as np

# Створення значень для осей
y_values = np.linspace(-3, 3, 100)  # Діапазон значень y
x_values = y_values  # Для y = x, x значення такі ж як y

# Створення графіка
plt.plot(y_values, x_values, linestyle='None')  # Лінія y = x

# Додавання точок L, M, N
points = {'L': (-1, -1), 'M': (0, 0), 'N': (1, 1)}
for label, (y, x) in points.items():
    plt.scatter(y, x, color="black")  # Малюємо точку
    plt.text(y, x, f" {label}", verticalalignment='center', color="black")  # Додаємо підпис

# Додавання осей
plt.axhline(0)  # Горизонтальна вісь
plt.axvline(0)  # Вертикальна вісь


plt.show()
