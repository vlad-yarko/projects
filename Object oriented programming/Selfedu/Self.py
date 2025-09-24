class Human:
    color = "black"
    base_action = "Live"
    def eating(self, action):
        self.action = action

    def passport(self):
        print(self.action, self.color)


person_1 = Human()
person_1.eating("Poop")
person_1.passport()
person_2 = Human()
person_2.eating("Work")
person_2.passport()
Human.eating(person_1, "Eat")
Human.passport(person_2)
