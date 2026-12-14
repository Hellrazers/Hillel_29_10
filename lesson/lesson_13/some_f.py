import logging.config

from constant import *

logging.config.fileConfig(CON_PATH.joinpath('lesson', 'lesson_13', 'logging_config.ini'))

# # Використання логера
logger = logging.getLogger('sampleLogger')


def request(return_status, some_response, **kwargs):
    str_to_log = ''
    if kwargs.get('method') in ['GET', 'DELETE']:
        str_params = kwargs.get('params') or 'None'
        str_to_log = f'-> Requesting {kwargs["method"]} to {kwargs.get('path')} Params: {str_params}'
    else:
        str_to_log = f'-> Requesting {kwargs["method"]} to {kwargs.get('path')} data: {kwargs.get("data")}'
    logger.info(str_to_log)
    resp = {'status': return_status, 'response_body': some_response}
    logger.info(f'<- Response with status code: {resp.get('status')} {some_response or ''}')
    return resp


class User:
    def __init__(self):
        self.path = '/users'

    def get_users_list(self, params, resp_return, status_code=200):
        rsp = request(params=params, method='GET', path=self.path, return_status=status_code, some_response=resp_return)
        assert rsp.get('status') == status_code
        return rsp.get('response_body')

    def delete_user_by_id(self, resp_return, user_id,  status_code=200):
        rsp = request( method='DELETE', path=self.path + f'/{user_id}',
                       return_status=status_code, some_response=resp_return)
        assert rsp.get('status') == status_code
        return rsp.get('response_body')