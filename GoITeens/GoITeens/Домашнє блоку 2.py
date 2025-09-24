name = "Vlad"
city = "Kyiv"
age = "15"
pet = "dog"
print(f"My name is {name}", f"I live in {city}", f"I am {age} year old", f"I have {pet}", sep="\n")
print()


def s(a, b, h, res):
    f = (a + b) / 2 * h
    if f == res:
        return True
    else:
        return False


n1 = int(input("Enter a: "))
n2 = int(input("Enter b: "))
n3 = int(input("Enter h: "))
r = int(input("Enter your expected result: "))

print(s(n1, n2, n3, r))
