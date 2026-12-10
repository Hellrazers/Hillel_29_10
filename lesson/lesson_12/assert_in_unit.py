import unittest

from assertpy import assert_that, soft_assertions


def soft_assert(ar_r, exp_r):
    list_of_assert = []
    for index, value in enumerate(ar_r):
        try:
            assert ar_r == exp_r[index], f'Actual {value} result is not equal to expected result {exp_r[index]}'
        except AssertionError as error:
            list_of_assert.append(error)
    assert len(list_of_assert) == 0, list_of_assert


class UnitTest(unittest.TestCase):
    def test_assert(self):
        self.assertEqual(200, 200)
        assert  200 == 200
        assert_that(200).is_equal_to(200)

        self.assertAlmostEqual(1, 3 , delta=1)

        self.assertIn(200, [1, 2, 200])
        # soft_assert([200, 2, 'a'], [200, 2, 'a'])

        with soft_assertions():
            assert_that(200).is_equal_to(200)
            assert_that(False, 'ЩО ВИ САМЕ ВАЛІДУЄТЕ ДЛЯ КРАЩОГО РОЗУМІННЯ').is_true()
            assert_that(None, 'ВАЛІДУЄМО ЩО РЕСПОНС АЙДІ ПОВЕРНУЛАСЬ НЕ ПУСТИМ').is_not_none()
    # assert 200 == 200
        # assert 1 != 1
        # assert 'a' == 'a'


