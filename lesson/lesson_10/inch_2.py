class Animal:
    common_field = "111111"

    def __init__(self, name, color, new_v):
        self.name = name
        self.color = color
        self.new_v = new_v


    def call_my_name(self):
        print(f'I\'m {self.name}')

class Cat(Animal):
    common_field = "22222"

    def __init__(self, has_tail, **kwargs):
        super().__init__(**kwargs)
        self.has_tail = has_tail


    def say_meow(self):
        print(self.has_tail)

    def play_game(self):
        print(f'{self.name}  {self.has_tail} 111111111')


class Dog(Animal):
    common_field = "333333"

    def __init__(self,  is_alive, **kwargs):
        super().__init__(**kwargs)
        self.is_alive = is_alive

    def say_gav(self):

        print(self.is_alive)

    def play_game(self):
        print(f'{self.name}  {self.is_alive} 2222222222')

class CatDog( Dog, Cat):
    # common_field = "4444"

    def __init__(self, is_cat_dog, **kwargs):
        super().__init__(**kwargs)
        self.is_cat_dog = is_cat_dog


    # def play_game(self):
    #     print(f'{self.name}  {self.is_alive} 33333')



print(CatDog.__mro__)

cat_dog = CatDog(name='cat_dog', color='blue', has_tail=True, is_cat_dog=True, is_alive=True, new_v=True)

cat_1 = Cat(name='cat', color='blue', has_tail=True, new_v=True)
# (cat_1.play_game())
(Dog(name='dog', color='asd', is_alive=True, new_v=False).play_game())


cat_dog.play_game()
print(CatDog.common_field)
print(CatDog.mro())