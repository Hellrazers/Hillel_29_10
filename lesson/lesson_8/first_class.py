class Car:

    ENGINE = 'engine'
    color = 'red'

    def __init__(self, wheel, color = 'black'):
        self.wheel = wheel
        self.color = color

    def fun_str(self):
        print(f'My class with params: {self.wheel} {self.color}')

    def change_wheel(self, value_to_change):
        self.wheel = value_to_change

car_1 = Car(wheel=5, color='white')
car_4 = Car(wheel=5, color='white')

car_2 = Car(wheel=True)
# car_2.wheel = 1
print(car_1.wheel)
print(car_1.color)
print(car_1.ENGINE)

print(car_2.wheel)

print(car_2.color)
print(car_2.ENGINE)

Car.ENGINE = 'engine_2'
car_3 = Car(wheel=5)
car_4.change_wheel(value_to_change='change wheel')
print(car_3.ENGINE, car_3.wheel, car_3.color)
print(type(car_4))
print(id(car_1) == id(car_4))

car_4.fun_str()
# class Car1:
#     pass

# Car1().ENGINE = 'engine_1'