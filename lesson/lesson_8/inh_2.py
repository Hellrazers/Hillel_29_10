class SomeAnimal:
    def __init__(self, legs, some_value):
        self.legs = legs
        self.some_value = some_value


class Animal(SomeAnimal):

    HAS_TAIL = True

    def __init__(self, name, age,some_value, color = 'black', legs = 4, ):
        super().__init__(legs, some_value)
        self.name = name

        self.age = age
        self.color = color

    def make_sound(self):
        print(f'{self.name} i`m a dog')

    def say_my_name(self):
        print(f'My name is {self.name}')


class Dog(Animal):

    def __init__(self, is_live, call_dogs,name,legs, age,some_value, color = 'black', breed = 'Buldog'):
        super().__init__(name, age, color, legs, some_value)
        self.is_live = is_live
        self.call_dogs = call_dogs
        self.breed = breed


dog_1 = Dog(name='Dog', age=40, color='blue', is_live = True, call_dogs = 'Ivan', legs = 4, some_value=5)
print(dog_1.__dict__)
