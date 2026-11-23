

class Car:

    VALUE = 5
    def __init__(self, wheel_count):
        self.wheel_count = wheel_count
        something_to_count = 0

    def wheel_count_v2(self):
        self.something_to_count =5
        return self.wheel(self.wheel_count)


    @property
    def wheel_count_v4(self):
        return self.wheel(self.wheel_count)


    @classmethod
    def wheel_3 (cls, amount):
        return cls.VALUE + amount

    @staticmethod
    def wheel(arg):
        return 1 + arg




print(Car.wheel_3(4))

Car.wheel_count = 4

print(Car(5).wheel_count)

toyota = Car(5)
vols = Car(5)


print(Car.wheel(11))
print(toyota.wheel_count_v2())
print(toyota.wheel_count_v2())


print(Car.wheel_3(4))

print(toyota.wheel_count_v2(), Car.wheel_count_v2(Car(5)))
print(toyota.wheel_count_v4)


class Toyota:
    some_list = []
    def __init__(self, list_ = None):
        self.list_ = list_ or []

toyota_1 = Toyota()
toyota_1.list_.append(11)

toyota_2 = Toyota()
toyota_1.some_list.append(111)
print(toyota_1.list_)
print(toyota_2.list_)
toyota_2.some_list.append(11231231231)


print(Toyota.some_list)

for toyota in Toyota.some_list:
    print(toyota)
