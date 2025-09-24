print(len(set([i.strip(".,;:-?!") for i in input().lower().split()])))

def information_of_text(text):
    unique = set([i.strip(".,;:-?!") for i in text.lower().split()])
    return (f"Загальна кількість символів: {len(text)}",
            f"Кількість слів у тексті: {len(text.split())}",
            f"Кількість речень у тексті: {len(text.split("."))}",
            f"Загальна кількість унікальних слів (без урахування регістру): {len(unique)}",
            f"Список унікальних слів: {list(unique)}")


t = input("Enter your text with space after dot please\n")
print(*information_of_text(t), sep="\n")
