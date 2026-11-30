# Поїзд складається з вагонів, перший вагон — локомотив.
#
# У поїзді може бути тільки один локомотив.
#
# Локомотив не може перевозити пасажирів.
#
# Кожен звичайний вагон може перевозити не більше 10 пасажирів.
import random
from traceback import print_tb


class Passanger:
    def __init__(self, item_id, name, gender):
        self.name = name
        self.item_id = item_id
        self.gender = gender

    def __repr__(self):
        return f'Passanger №{self.item_id} {self.name}'


class Wagon:
    MAX_PASSANGERS = 10

    def __init__(self, is_locomotive: bool = False):
        self.is_locomotive = is_locomotive
        self.list_passangers = []
        self.couter_of_passangers = 0

    def __repr__(self):
        if self.is_locomotive:
            return 'Locomotive'
        return f'Wagon({len(self.list_passangers)})'

    def add_passanger(self, item_id: int, name: str, gender: str):
        if self.is_locomotive:
            raise ValueError('Локомотив не може містити пасажирів')
        if len(self.list_passangers) > self.MAX_PASSANGERS:
            raise ArithmeticError('Ми не можемо додати більше пасажирів')
        self.list_passangers.append((Passanger(item_id, name, gender)))
        self.couter_of_passangers += 1


class Train:
    def __init__(self):
        self.__train: list[Wagon] = [Wagon(is_locomotive=True), ]

    def add_wagon(self, wagon: Wagon):
        if wagon.is_locomotive:
            raise ValueError('Локомотивів не може бути більше 1')
        self.__train.append(wagon)

    @property
    def train(self):
        return (self.__train)


import faker

f = faker.Faker()
wagon_1 = Wagon()
for id_passanger in range(1, 11):
    if random.random() > 0.5:

        wagon_1.add_passanger(item_id=id_passanger, name=f.name_male(), gender='male')
    else:
        wagon_1.add_passanger(item_id=id_passanger, name=f.name_female(), gender='female')

print(wagon_1.list_passangers)
train_1 = Train()
train_1.add_wagon(wagon_1)
print(train_1.train)
male_counter, female_counter = 0, 0
for passanger in wagon_1.list_passangers:
    if passanger.gender == 'male':
        male_counter += 1
    else:
        female_counter += 1
        # print(passanger.name  )

if male_counter > female_counter:
    print('Хлопців уц вагоні більше')

elif male_counter == female_counter:
    print('Хлопців і дівчат порівну')
else:
    print('Дівчат у вагоні більше')

for wagon_id in range(2, 10):
    wagon = Wagon()
    train_1.add_wagon(wagon)
    start_wagon = 2
    id_passanger = 1

    for passanger in range(1, Wagon.MAX_PASSANGERS + 1):

        if random.random() > 0.5:

            wagon.add_passanger(item_id=passanger, name=f.name_male(), gender='male')
        else:
            wagon.add_passanger(item_id=passanger, name=f.name_female(), gender='female')

    # if train_1.train[start_wagon].couter_of_passangers == 10:
    #     start_wagon += 1
    # if len(train_1.train) == start_wagon:
    #     break
print(train_1.train)
