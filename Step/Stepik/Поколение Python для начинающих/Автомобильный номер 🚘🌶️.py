# <БУКВА><ЦИФРА><ЦИФРА><ЦИФРА><БУКВА><БУКВА>_<ЦИФРА><ЦИФРА>
# <БУКВА><ЦИФРА><ЦИФРА><ЦИФРА><БУКВА><БУКВА>_<ЦИФРА><ЦИФРА><ЦИФРА>

let = "АВЕКМНОРСТУХ"
n = input()

if len(n) == 9 and n[0].isalpha() and n[0] in let and n[1].isdigit() and n[2].isdigit() and n[3].isdigit() and n[4].isalpha() and n[4] in let and n[5].isalpha() and n[5] in let and n[7].isdigit() and n[8].isdigit() and n[6] == "_":
    print("YES")
elif len(n) == 10 and n[0].isalpha() and n[0] in let and n[1].isdigit() and n[2].isdigit() and n[3].isdigit() and n[4].isalpha() and n[4] in let and n[5].isalpha() and n[5] in let and n[7].isdigit() and n[8].isdigit() and n[9].isdigit() and n[6] == "_":
    print("YES")
else:
    print("NO")


s = input()
flag = 'NO'
correct_letters = 'АВЕКМНОРСТУХ'

if 9 <= len(s) <= 10:
    letters = s[0] + s[4:6]
    digits = s[1:4] + s[7:]
    underscore = s[6]

    if digits.isdigit() and underscore == '_':
        flag = 'YES'

    for c in letters:
        if c not in correct_letters:
            flag = 'NO'
            break

