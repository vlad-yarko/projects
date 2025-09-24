import random

class Hero:
    def __init__(self, gun, level_hp, level_gun, armor_level, name):
        if gun == "Knife":
            gun = 10
            gun_name = "Knife"
        elif gun == "Glock":
            gun = 20
            gun_name = "Glock"
        elif gun == "Revolver":
            gun = 50
            gun_name = "Revolver"
        self.gun = gun
        self.hp = self.base_hp * level_hp
        self.power = gun * level_gun
        self.name = name
        self.gun_name = gun_name
        self.level_gun = level_gun
        self.armor = self.base_armor * armor_level


    def attack(self, target):
        target.got_damage(dam=self.power)
        print(f"{self.name} attack {target.name}| {target.name} has {target.hp} hp (-{self.power})")

    def got_damage(self, dam):
        if random.random() < 0.1:
            dam = dam.self.crit_change
        dam = dam * (100 - self.armor) / 100
        dam = round(dam)
        self.hp -= dam

    def alive(self):
        return self.hp > 0

    def crit_change(self, dam):
        return dam * 2

def fight(hero_1, hero_2):
    print(f"{hero_1.name} has {hero_1.hp} hp | {hero_1.gun_name} {hero_1.level_gun} level")
    print(f"{hero_2.name} has {hero_2.hp} hp | {hero_2.gun_name} {hero_2.level_gun} level")
    while hero_1.alive() and hero_2.alive():
        hero_1.attack(target=hero_2)
        if hero_2.alive():
            hero_2.attack(target=hero_1)

    print(f"{hero_1.name} {'is alive' if hero_1.alive() else 'is dead'}")
    print(f"{hero_2.name} {'is alive' if hero_2.alive() else 'is dead'}")


class Human(Hero):
    base_hp = 200
    name = "Human"
    base_armor = 7

class Pig(Hero):
    base_hp = 150
    name = "Pig"
    base_armor = 0

Human_c = Human("Knife", 1, 1, 1, "Human")
Pig_c = Pig("Glock", 1, 1, 1, "Pig")

fight(hero_1=Human_c, hero_2=Pig_c)







