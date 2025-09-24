class MyList(list):
    def sum(self):
        return sum(self)


print(MyList([1, 2, 3]).sum())