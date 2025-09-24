name, subject, score = input("So, what's your name?: "), input("And what is your favorite subject?: "), int(input("What score do you have?: "))
print(f"Учень: {name}", f"улюблений предмет: {subject}", f"бал: {score}", sep="\n")

print("\n".join("*" * i for i in range(10)))