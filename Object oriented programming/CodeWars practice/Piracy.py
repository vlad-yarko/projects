from random import *
class Ship:


    def characteristics(self, draft, crew):
        self.draft = choice(range(0, draft + 1))
        self.crew = choice(range(0, crew))

    def IsItWorthy(self):
        if self.draft - self.crew * 1.5 >= 20:
            print(self.draft - self.crew)
            return True
        else:
            print(self.draft - self.crew)
            return False

ship_1 = Ship()
ship_1.characteristics(30, 10)
print(ship_1.IsItWorthy())
