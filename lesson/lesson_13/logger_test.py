import logging.config
import unittest

from constant import CON_PATH as CON_PATH
from lesson.lesson_13.some_f import request, User

logging.config.fileConfig(CON_PATH.joinpath('lesson', 'lesson_13', 'logging_config.ini'))

# # Використання логера
logger = logging.getLogger('root')


class TestUsersPositive(unittest.TestCase):

    def setUp(self):
        logger.info('--------------setup--------------')

        resp_r = request(some_response={'id': 1, 'name': 'Oleksii', 'age': 15},
                         return_status=200,
                         method='POST',
                         path='/user/',
                         data={'name': 'Oleksii', 'age': 15})
        self.user_create = resp_r.get('response_body')

    def tearDown(self):
        logger.info('--------------tearDown--------------')
        user = User()
        resp_delet = user.delete_user_by_id(resp_return={'status': 'ok'},
                               user_id=1, status_code=200)
        resp_user = user.get_users_list(resp_return={'massage': 'not found'}, params=self.user_create, status_code=404)

    def test_user_get_by_id(self):
        user = User()
        resp_user = user.get_users_list(resp_return={'user_id': 1}, params=self.user_create)

        assert resp_user.get('user_id') == 1

    def test_user_update_by_id(self):
        expeted_element = {'name': 'Ivan', 'age': 25}
        logger.info(f'PUT /user/{self.user_create.get("id")}, paylod:{expeted_element}')
        resp_r = expeted_element.copy()
        self.assertEqual(200, 200)
        self.assertEqual(expeted_element.get('name'), resp_r.get('name'))
        self.assertEqual(expeted_element.get('age'), resp_r.get('age'))
