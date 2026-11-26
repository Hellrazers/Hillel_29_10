class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value == '':
            raise ValueError("Name cannot be empty")

        self._name = value

    @property
    def age(self):
        return self._age


    @age.setter
    def age(self, age):
        if age < 18:
            raise ValueError('age must be less than or equal to 18')
        # super().__setattr__('age', age)
        self._age = age


p_1 = Person('asd', 18)
print(p_1.name)
print(p_1.age)
print(p_1.__dict__)