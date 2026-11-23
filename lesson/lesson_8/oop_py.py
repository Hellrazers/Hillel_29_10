
class Bank:

    def __init__(self):
        self.__deposit = 0
        self._show_value = True
    def dep_value(self, add_amount):
        self.__deposit += add_amount

    def show_balance(self):
        print(f'Your balance is {self.__deposit}')


account_1 = Bank()

# account_1.deposit = 100

account_1.dep_value(111111)
account_1._show_value
account_1.show_balance()
account_1._Bank__deposit = 0
print(account_1.__dict__)