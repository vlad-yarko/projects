def create_slang():
    all_slang = {}
    n = int(input())
    for i in range(n):
        slang = input().split(': ')
        slang[0] = slang[0].upper()
        all_slang.update(dict([slang]))
    return all_slang


def find_slang():
    slang = create_slang()
    lst_of_your_slang = []
    m = int(input())
    for i in range(m):
        your_slang = input().upper()
        lst_of_your_slang.append(slang.get(your_slang, "Не найдено"))
    print('\n'.join(lst_of_your_slang))


find_slang()


