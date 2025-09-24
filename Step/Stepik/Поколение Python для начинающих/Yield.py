
def generetion(number):
    variable_number = 1
    for i in range(1, number + 1):
        variable_number *= i
        yield variable_number

for _ in generetion(15):
    print(_, end="\n")