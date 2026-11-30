#
#
# class Car:
#
#     def __init__(self, age, color):
#         self.age = age
#         self.color = color
#
#
#     def change_age(self, new_age):
#         self.age += new_age
#
#     # def __repr__(self):
#     #     return f'{self.color} {self.age}'
#
# class Ford:
#
#     def __init__(self, car: Car, model):
#         self.car = car
#         self.model = model
#
#
#
#
# car_1 = Car(1997, 'Red')
#
#
# mustang = Ford(car_1, 'Mustang')
#
#
# print(mustang.car.age)
#
# mustang.car.change_age(23)
# print(mustang.car.age)
#
# print(mustang.__dict__)
#
#
#
import random


class User:
    def __init__(self, name, age, id_):
        self.name = name
        self.age = age
        self.id_ = id_

    def __repr__(self):
        return f'id:{self.id_} name:{self.name} age:{self.age}'

class ListUser:
    def __init__(self, list_users = None):
        self.list_users: list[User] = list_users or []
        # self.len_list_usersuser = len(list_users)

    def __len__(self):
        return len(self.list_users)


import faker


f = faker.Faker()
list_user_1 = ListUser()

for i in range(1, 10):
    user = User(name=f.name(), age=random.choice(range(1, 99)), id_=i)
    list_user_1.list_users.append(user)


print(list_user_1.list_users)

for user in list_user_1.list_users:
    if user.age > 25:
        print(f'user_id:{user.id_}')
