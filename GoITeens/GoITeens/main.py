# Користувач вводить повідомлення та ключ
message = input("Введіть повідомлення: ")
key = int(input("Введіть ключ: "))


# Зашифровуємо повідомлення
encrypted_message = ""
for char in message:
    if char.isalpha():
        shift = ord('a') if char.islower() else ord('A')
        encrypted_char = chr((ord(char) - shift + key) % 26 + shift)
        encrypted_message += encrypted_char
    else:
        encrypted_message += char


# Виводимо зашифроване повідомлення
print("Зашифроване повідомлення:", encrypted_message)


# Декодуємо повідомлення
decoded_message = ""
for char in encrypted_message:
    if char.isalpha():
        shift = ord('a') if char.islower() else ord('A')
        decrypted_char = chr((ord(char) - shift - key) % 26 + shift)
        decoded_message += decrypted_char
    else:
        decoded_message += char


# Виводимо початкове повідомлення
print("Декодоване повідомлення:", decoded_message)