arr = [2, 3, 5, 7, 11]

def concise(elements, element):
    for i in range(len(elements)):
        if i == elements[element]:
            return i
    return "Not found"

print(concise(arr, 1))