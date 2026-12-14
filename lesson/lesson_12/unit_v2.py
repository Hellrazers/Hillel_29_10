import unittest

from constant import CONST_PATH


from lesson.lesson_7.args_requ import sc_list_2
print(CONST_PATH.joinpath('lesson','lesson_13', 'logging_config.ini'))
import logging.config
logging.config.fileConfig(CONST_PATH.joinpath('lesson','lesson_13', 'logging_config.ini'))

# # Використання логера
logger = logging.getLogger('sampleLogger')



class TestUsersPositive(unittest.TestCase):

    def setUp(self):
        logger.info('--------------setup--------------')
        logger.info('POST /user/, paylod:{name: Oleksii, age:15}')
        resp_r = {'id': 1,'name' : 'Oleksii', 'age' : 15}
        self.user_create = resp_r

    def tearDown(self):
        logger.info('--------------tearDown--------------')
        logger.info(f'DELETE /user/{self.user_create.get("id")}, paylod:(name: Oleksii, age:15)')
        self.assertEqual(200, 200)

    def test_user_get_by_id(self):
        logger.info(self.user_create)
        logger.info(f'GET /user/{self.user_create.get("id")}')
        logger.info('respose')
        self.assertEqual(200, 200)

    def test_user_update_by_id(self):
        expeted_element = {'name' : 'Ivan', 'age' : 25}
        logger.info(f'PUT /user/{self.user_create.get("id")}, paylod:{expeted_element}')
        resp_r = expeted_element.copy()
        self.assertEqual(200, 200)
        self.assertEqual(expeted_element.get('name'), resp_r.get('name'))
        self.assertEqual(expeted_element.get('age'), resp_r.get('age'))


class TestUsersNegative(unittest.TestCase):

    GLOBAL_UID_404 = 123123123123

    def setUp(self):
        logger.info('--------------setup--------------')
        logger.info(f'GET /users')
        resp = [{'id': 1, 'name': 'Oleksii', 'age': 15}, {'id': 2, 'name': 'Oleksii123', 'age': 15},
                {'id': 3, 'name': 'Oleksi123123i', 'age': 15}]
        logger.info(resp)
        self.user_create = resp

    def test_user_get_by_id_404(self):
        logger.info(f'GET /user/{self.GLOBAL_UID_404}')
        logger.info('respose')
        self.assertEqual(404, 404)
        self.assertEqual('Not Found', 'Not Found')

    def test_user_post_by_id_409(self):
        resp = self.user_create
        logger.info(f'POST /user/, paylod:name: {resp[0].get('name')}, age:{resp[0].get('age')}')
        logger.info(f'status:409, massage: CONGLICT')


    def test_smt(self):
        value = 1

        list_obj = sc_list_2(value)
        self.assertEqual(len(list_obj), 1)

if __name__ == '__main__':
    un_test = unittest.main(verbosity=0)
