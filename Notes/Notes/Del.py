lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def rem(arr):
    del arr[::2]
    return arr

print(rem(lst))