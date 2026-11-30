from abc import ABC, abstractmethod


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
