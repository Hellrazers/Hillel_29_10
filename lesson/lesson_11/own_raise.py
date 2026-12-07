
class TooLargeValueError(Exception):
    def __init__(self, first_value):
        first_value = len(first_value)


        self.massage = f'довжина {first_value} має бути менше ніж 5'
        super().__init__(self.massage)

value = [1, 2, 3, 4, 5, 1]
if __name__ == '__main__':
    if len(value) > 5:
        raise TooLargeValueError(value)