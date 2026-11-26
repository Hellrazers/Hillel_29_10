class Person:
    def __init__(self, name, age, list_childs):
        self.name = name
        self.age = age
        self.childs = list_childs

    def type_validate(self, key, value):
        if (key == 'age' or key == 'name') and not isinstance(value, (str, int)):
            raise AttributeError(f'{type(value)} should be str or int')

    def validate_age(self, key, value):
        if (key == 'age') and value < 18:
            setattr(self, 'young', True)

    def validate_not_none(self, value):
        if value is None :
            raise ValueError('value cannot be None')

    def validate_list(self, value):
        for item in value:
            if type(item) != str:
                raise ValueError(f'{item}: {type(item)} should be str')

    def __setattr__(self, key, value):
        print(f"Setting {key} to {value}")
        self.type_validate(key, value)
        self.validate_age(key, value)
        self.validate_not_none(value)
        if key == 'childs':
            if type(value) != list:
                raise ValueError('childs must be a list')
            self.validate_list(value)


        super().__setattr__(key, value)

    def some_method(self):
        self.age += 1


    def add_child(self, child):
        self.childs = person_1.childs + [child]


person_1 = Person(name='as', age=17, list_childs=['Ivan', '123'])
print(person_1.__dict__)

person_1.age = 22
print(person_1.__dict__)

person_1.some_method()
print(person_1.__dict__)

# person_1.childs = person_1.childs + ['asd']

# person_1.childs = set(person_1.childs)
# person_1.childs.remove('Ivan')
# person_1.childs.remove('oleg')

print(person_1.__dict__)

person_1.asdasd = 123

setattr(person_1, 'new_key_set_attr', '123123')

print(person_1.__dict__)

print(getattr(person_1, 'new_key_set_attr', None))


if getattr(person_1, 'new_key_set_attr', None):
    print('знайшло об\'єкт')
person_1.add_child(123)
print(person_1.__dict__)