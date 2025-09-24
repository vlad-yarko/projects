def convertation(text, type, language, step):
    new_string = ""
    if type == "cezar":
        if language == 'en':
            for i in text:
                a = ord(i)
                if i.isalpha:
                    if ord(i) > 123
                    new_string += chr(a + step)
                else:
                    new_string += i
        elif language == 'ru':
            pass
        else:
            pass
    elif type == "usual":
        if language == 'en':
            pass
        elif language == 'ru':
            pass
        else:
            pass
    else:
        pass