west_continents = ["North America", "South America"]
east_continents = ["Eurasia", "Africa", "Australia", "Antarctica"]
all_continents = west_continents + east_continents
all_continents.sort()
print(all_continents)

students = [["Andrew", 12], ["Vlad", 15], ["Albert", 174], ["Andrew", 1]]
print(*[sum(i.count("Andrew") for i in students)])
