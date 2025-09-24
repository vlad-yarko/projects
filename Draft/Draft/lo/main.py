from time import perf_counter

class Sum:




    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        print("Object is done")
        return instance

    def __init__(self, name, *args):
        self.args = args
        self.name = name

    def total(self):
        print(f"{self.name} has sum {sum(self.args)} of its numbers")



number_1 = Sum("Fibbonachi", 1, 4, 6, 8, 3, 6, 8, 4)
number_2 = Sum("Pales", 1, 4, 6, 8, 3, 6, 8, 4, 35, 66, 3)
number_3 = Sum("Poseidon")
number_4 = Sum("Zeus", 3,6,7,34,2,6,84,795,)
number_1.total()
number_2.total()
number_3.total()
number_4.total()

