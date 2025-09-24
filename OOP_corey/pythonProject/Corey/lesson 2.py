# class Pups:
#     """Test class"""
#     quantity_of_pups = 0
#
#     def __init__(self, name):
#         self.name = name
#
#         Pups.quantity_of_pups += 1
#
#     def edit_name(self, name):
#         """Can edit name of instance of class"""
#         self.name = name
#
#
# pups1 = Pups('jo')
# pups2 = Pups('bo')
#
# print(pups1.edit_name.__doc__)
#
# print(Pups.__doc__)


class Boost:
    boost = 2

    def __init__(self, name):
        self.name = name * self.boost

        Boost.boost += 1
        self.boost = Boost.boost


instance1 = Boost('bobo')
print(instance1.boost)
instance2 = Boost('lolo')

print(instance1.name, instance1.boost)
print(instance2.name, instance2.boost)