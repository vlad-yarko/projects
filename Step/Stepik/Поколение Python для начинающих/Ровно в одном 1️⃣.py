def is_one_away(word1, word2):
    flag = True
    if len(word1) == len(word2) and word1 != word2:
        for i in range(len(word1)):
            if word1[i] != word2[i]:
                flag = False
                break
        if flag:
            return True
        flag = True
        for j in range(i + 1, len(word2)):
            if word1[j] != word2[j]:
                flag = False
                break
        if flag:
            return True
    return False


n1, n2 = input(), input()
print(is_one_away(n1, n2))



def is_one_away(word1, word2):
    return len([i for i in word1 if i not in word2]) == 1 and len(word1) == len(word2)

# считываем данные
txt1 = input()
txt2 = input()

# вызываем функцию
print(is_one_away(txt1, txt2))
