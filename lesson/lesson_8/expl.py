# import random
from random import choice, random
import faker
f = faker.Faker(locale='uk_UA')



class Example:
    global_variable = 10  # Глобальна змінна для класу

    def __init__(self):
        self.id = choice(range(1000))
        self.name = f.name()
        self.work = f.job()

    def example_method(self):
        local_variable = 5  # Локальна змінна для методу
        return local_variable

    def example_method_2(self):
        print(self.local_variable)

    # def __str__(self):
    #     return f'Я ТУТ БУДУ ДРУКУВАТИ {self.global_variable}'

    def __repr__(self):
        return f'Example=(id={self.id}, name={self.name}, work={self.work})'


ex = Example()
# (ex.example_method_2())(p
print(ex.example_method())  # Виведе "5"
print(ex.global_variable)  # Виведе "10"
print(ex.__dict__)

print(f'Я ТУТ БУДУ ДРУКУВАТИ {Example.global_variable}')

print(str(ex))
print((ex))

list_element = [ex, Example(), Example()]

print(list_element)