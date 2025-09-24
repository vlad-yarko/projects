from webcolors import name_to_rgb
try:
    print(name_to_rgb(input().lower()))
except ValueError:
    print("Колір не знайдено")
