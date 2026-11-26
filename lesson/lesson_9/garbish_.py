

asd = 'asdasd'
print(asd)
# del asd
print(asd)


class Memory:

    def __del__(self):
        print(f'I delete {self.__class__.__name__}')


memory = Memory()
print('memory')

# del memory
print('memory')

# del memory
# print(memory)