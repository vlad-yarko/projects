class Zombie:
        def __init__(self, level):
                self.level = level
                self.healt = 100 * level
                self.attack = 25 * level
        def attack_1(self):
                return (f"This is my attack: {self.attack}")


little_zombie = Zombie(level=3)
print(little_zombie.attack)

print(little_zombie.attack_1())

