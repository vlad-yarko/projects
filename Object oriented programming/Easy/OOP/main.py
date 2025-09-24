# # class Buddy:
# #     n = 15.0
# #
# #
# # Buddy.n = 51.0
# # print(Buddy.n)
# # Buddy.x = "Hello world"
# # del Buddy.n
# # print(Buddy.__dict__)
#


# class B:
#     a = 2
#     b = 4
# print(getattr(B, "a") + getattr(B, "b"))
# print(getattr(B, "bx", "There's no such attribute"))




class Person:
    age = 20
    height = 170


person_1 = Person()
person_2 = Person()

person_1.height = 160
person_2.hair = "Black"

print(Person.age)