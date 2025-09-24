f = input()
f1 = input()
f2 = input()

numbers1 = min(len(f), len(f1), len(f2))
if len(f) == numbers1:
    print(f)
else:
    print(f1, f2)