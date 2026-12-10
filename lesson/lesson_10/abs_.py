from abc import ABC, abstractmethod

def sc_fn(first: int | float, second: str) -> str:
    '''
    ми вводимо 2 параметри і множимо стр на інт
    :param first: якись стр паметр...
    :param second: якись int паметр...
    :return: result of pow this action
    '''
    value_ = f'{first} world' * second
    return value_

class DB(ABC):

    @abstractmethod
    def db_login(self):
        pass

    @abstractmethod
    def db_conn(self):
        pass

    @abstractmethod
    def db_close(self):
        # print('db close conn ')
        # raise ValueError
        pass


class MySQL(DB):
    name = 'MySQL:'

    def db_login(self):
        print(f'db login {self.name}')

    def db_conn(self):
        print(f'db conn successful {self.name}')

    # def db_close(self):
    #     print(f'db close {self.name}')


print('_--------------')

mysql = MySQL()

mysql.db_login()
mysql.db_conn()
mysql.db_close()
