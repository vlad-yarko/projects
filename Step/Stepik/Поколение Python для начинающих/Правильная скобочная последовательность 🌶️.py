def is_correct_bracket(text):
    ln = len(text)
    count = 0
    if len(text) % 2 != 0:
        return False
    while text.find("()") != -1:
        count += text.count("()")
        text = text.replace("()", "")
    if count * 2 == ln:
        return True
    return False


n = input()
print(is_correct_bracket(n))
