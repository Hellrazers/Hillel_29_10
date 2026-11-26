class Car:

    def __init__(self, wheels, color):
        self.all_cars = ['bmw', 'toyota', 'subaru']
        self.wheels = wheels
        self.color = color

#gt > | ge>= | lt < | le <=

    def __eq__(self, other):
        if isinstance(other, Car):
            return self.wheels == other.wheels and self.color == other.color
        elif isinstance(other, list):
            return self.wheels == other[0] and self.color == other[1]
        elif isinstance(other, dict) and other.get('wheels_car') is not None:
            return self.wheels == other.get('wheels_car') and self.color == other.get('cl_car')
        elif isinstance(other, dict) and other.get('wheels') is not None:
            return self.wheels == other.get('wheels') and self.color == other.get('cl_car')

    def __gt__(self, other):
        if isinstance(other, Car):
            return self.wheels > other.wheels
        elif isinstance(other, list):
            return self.wheels > other[0]
        elif isinstance(other, dict) and other.get('wheels_car') is not None:
            return self.wheels > other.get('wheels_car')
        elif isinstance(other, dict) and other.get('wheels') is not None:
            return self.wheels > other.get('wheels')






    def __len__(self):
        return 1230

    def __str__(self):
        return f'{self.all_cars}'

car_1 = Car(wheels=3, color='black')
car_2 = Car(wheels=3, color='black')
print(len(car_1.all_cars))
print(len(car_1))
# print(car_1)

list_car = [3, 'black']


dict_car = {'wheels': 4, 'cl_car': 'black'}
print(list_car[0] == car_1.wheels)

print(f'list_comp: {car_1 == list_car}')
print(car_1 == car_2)
print(f'dict_com: {dict_car == car_1}')



print(car_1 > dict_car)

print(car_1.__eq__(car_2))