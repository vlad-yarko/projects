def con_snake_case(text):
    lst = list(text)
    ind = 0
    for i in lst[1:]:
        ind += 1
        if i.isupper():
            lst.insert(ind, '_')
            ind += 1
    snake_case = ''.join(lst)
    return snake_case.lower()


print(con_snake_case(input()))
