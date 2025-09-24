from random import choice
class Human:
    colors = ("red", "black", "white", "milk", "tanned")

    def __init__(self, name):
        self.color = choice(self.colors)
        self.name = name

    def passport(self):
        print(f"{self.name} is {self.color}")
        if self.color == "black":
            print("You are so sexy")
        else:
            print("Fuck you shit")


human_1 = Human("John")
human_2 = Human("Alex")
human_1.passport()
human_2.passport()


