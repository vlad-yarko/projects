countries_and_cities = {i[0]: i[1:] for j in range(int(input())) for i in [input().split()]}
lst_of_countries = []
n = int(input())
for i in range(n):
    city = input()
    for key, value in countries_and_cities.items():
        if city in value:
            lst_of_countries.append(key)
print('\n'.join(lst_of_countries))
        