class StackData:
    def __init__(self):
        self.__values = list()

    @property
    def data(self):
        return self.__values

    def push(self, value):
        if value not in self.__values:
            self.__values.append(value)
        else:
            return 'Error'

    def pop(self, value):
        if value in self.__values:
            self.__values.remove(value)
        else:
            return 'Error'


data1 = StackData()

print(data1.data)
data1.push('lll')
data1.push('ajd;lkfa')
print(data1.data)
print(data1.pop('lll'))
print(data1.data)