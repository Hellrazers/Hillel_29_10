print(len('asdasda'))
print(len([1, 2, 3]))



class Toyota:

    wheel_count = 1

    def count_wheel(self):
        self.wheel_count += self.wheel_count
        print('Toyota', self.wheel_count)


class Doge:

    def count_wheel(self):
        print('Doge', 4)

toyota = Toyota()
toyota.count_wheel()

print()

doge = Doge()
doge.count_wheel()

print( 1 + 1 )

print('asdasd' + 'asd')


print(Toyota.wheel_count)