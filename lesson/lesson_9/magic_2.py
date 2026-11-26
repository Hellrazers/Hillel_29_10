
class Car:
    def __init__(self, model):
        self.model = model


    def __add__(self, other):

        list_cars = [*self.model, *other.model]
        return Car(list_cars)



car_f = Car(['ford', 'bwm', 'opel'])
car_a = Car(['honda', 'toyota'])



car_c = car_a + car_f
print(car_f.model)
print(car_a.model)

print(car_c.model)