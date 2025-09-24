class JoJo:
    is_gay = 'Yes'

    def __init__(self, name):
        self.name = name

    def pupsic(self):
        if self.name == 'jojo':
            return 'Sexy boy'
        return 'rag'


person1 = JoJo('ko')

print(person1.is_gay)

print(person1.pupsic())

print(JoJo.pupsic(person1))


class Pups:
    name = 'b'

    def __init__(self, name):
        self.name = name


pups1 = Pups('albert')
print(pups1.name)

print(Pups.name)