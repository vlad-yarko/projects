password = input()
print('YES' if all([len(password) >= 7, any(i.isupper() for i in password), any(i.islower() for i in password), any(i.isdigit() for i in password)]) else 'NO')