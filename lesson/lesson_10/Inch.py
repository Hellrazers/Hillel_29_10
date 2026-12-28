# __all__ = ['Cat', 'Dog', "CatDog"]


class Animal:
    def __init__(self, name, color, new_v):
        self.name = name
        self.color = color
        self.new_v = new_v


    def call_my_name(self):
        print(f'I\'m {self.name}')

class Cat(Animal):
    def __init__(self, name, color, has_tail, new_v):
        Animal.__init__(self,name, color, new_v)
        self.has_tail = has_tail


    def say_meow(self):
        print(self.has_tail)


class Dog(Animal):
    def __init__(self, name, color, is_alive, new_v):
        Animal.__init__(self,name, color, new_v)
        self.is_alive = is_alive

    def say_gav(self):
        print(self.is_alive)

class CatDog(Cat, Dog):
    def __init__(self, name, color, has_tail, is_alive, is_cat_dog, new_v):
        Cat.__init__(self, name, color, has_tail, new_v)
        Dog.__init__(self, name, color, is_alive, new_v)
        self.is_cat_dog = is_cat_dog

print(dir(CatDog))
#
# cat_1 = Cat("cat", color="red", has_tail=True)
# dog_1 = Dog("dog", color="blue", is_alive=True)
#
#
# print(cat_1.name)
# print(dog_1.name)
#
# cat_1.call_my_name()
# dog_1.call_my_name()

print(CatDog.__mro__)

print(bool.__mro__)


cat_dog = CatDog(name="cat", color="green", has_tail=True, is_alive=True, is_cat_dog=True, new_v=True)