import unittest
import assertpy
from assertpy import assert_that
from faker import Faker


SOME_VALUE = 5

def some_function():
    print('pass')

# print('as dasdasdad')

def fn_1(v_1: str | int, v_2: str | int) -> str:
    return str(v_1) + str(v_2)


class MyTest(unittest.TestCase):


    def test_example(self):
        # raise ValueError

        value_1 = False
        # assert_that(value_1, f'Впало по причині, що {value_1} не тру').is_true()

        assert value_1 == True, f'Впало по причині, що {value_1} не тру'
        assert 1 == 1


    def test_example_fail(self):
        value_1 = True
        self.assertTrue(value_1)
        # assert 1 == 2