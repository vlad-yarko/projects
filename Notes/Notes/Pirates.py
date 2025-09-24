import random

lst = (1, 2, 3, 4)
Ready = "Fire!"
Not_ready = "Shiver me timbers!"
ammo = [Ready, Not_ready]

class Pirates:
    def __init__(self, number_of_cannon):
        self.number_of_cannon = number_of_cannon

    def ready_or_no(self):
        return random.choice(ammo)




class Gunners(Pirates):
    pass

Gunner1 = Gunners(1)
Gunner2 = Gunners(2)
Gunner3 = Gunners(3)
Gunner4 = Gunners(4)
def fire(guns):
    all_guns = True
    for gun in guns:
        State = gun.ready_or_no()
        if State != Ready:
            print(f"{gun.number_of_cannon} is not ready")
            all_guns = False
        else:
            print(f"{gun.number_of_cannon} is ready")
    if all_guns:
        print(Ready)
    else:
        print(Not_ready)


fire([Gunner1, Gunner2, Gunner3, Gunner4])




