# print((int.__mro__))


class SomeAnimal:
    def __init__(self, legs, some_value):
        self.legs = legs
        self.some_value = some_value


class Animal(SomeAnimal):

    HAS_TAIL = True

    def __init__(self, name, age, color = 'black', **kwargs):
        super().__init__(**kwargs)
        self.name = name
        self.age = age
        self.color = color

    def make_sound(self):
        print(f'{self.name} i`m a dog')

    def say_my_name(self):
        print(f'My name is {self.name}')


class Dog(Animal):

    def __init__(self, is_live, call_dogs, breed = 'Buldog', **kwargs):
        super().__init__(**kwargs)
        self.is_live = is_live
        self.call_dogs = call_dogs
        self.breed = breed

    def make_sound(self):
        print('Grrrrrrrrrrrrrrrrr')
        print(self.name + ' i am a dog.')


class Breed(Dog):
    pass

class Cat(Animal):
    def make_sound(self):
        print('may')

dog_1 = Dog(name='Dog', age=40, color='blue', is_live = True,
            call_dogs = 'Ivan', legs=4, some_value=5)
print(dog_1.name)
print(dog_1.__dict__)
dog_1.make_sound()
cat_1 = Cat('Cat', 40, legs=5, some_value=6)
print(cat_1.__dict__)
cat_1.make_sound()

cat_1.make_sound()

cat_1.say_my_name()
dog_1.say_my_name()
