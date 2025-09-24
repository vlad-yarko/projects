from pprint import pp
words = {}


def coding():
    key = int(input('key> '))
    word = input('word> ')
    encrypted_message = ''
    for char in word:
        if char.isalpha():
            shift = ord('a') if char.islower() else ord('A')
            encrypted_char = chr((ord(char) - shift + key) % 26 + shift)
            encrypted_message += encrypted_char
        else:
            encrypted_message += char
    words[key] = encrypted_message


def uncoding():
    decoded_message = ""
    key = int(input('key> '))
    if key in words:
        for char in words[key]:
            if char.isalpha():
                shift = ord('a') if char.islower() else ord('A')
                decrypted_char = chr((ord(char) - shift - key) % 26 + shift)
                decoded_message += decrypted_char
            else:
                decoded_message += char
    else:
        key = int(input('key> '))
    words[key] = decoded_message


def see_words():
    pp(words, indent=4)


def error():
    print('Відсутня команда')


all_functions = {'coding': coding, 'uncoding': uncoding, 'show': see_words}
user_input = input('What do you want to do?(coding/uncoding/show)> ')
while user_input != 'quit':
    all_functions.get(user_input, error)()
    user_input = input('What do you want to do?> ')
else:
    print('Bye')