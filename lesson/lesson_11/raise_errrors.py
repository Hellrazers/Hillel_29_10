from contextlib import contextmanager

from lesson.lesson_11.own_raise import TooLargeValueError as TooLargeValueError


def db_login(login, password):
    if login == 'admin' and password == 123:
        db_login =  True
        print('db login')
        return db_login
    elif login is None and password is None: AttributeError('Креди пусті')
    elif type(login) != str or type(password) != int:
        raise TypeError('Логін має бути стр, а пасворд має бути інт')
    elif len(login) > 5: raise TooLargeValueError(len(login))

    else:
        raise ValueError('не правильний логін чи пароль')


def db_conn():
    print('db  conn ')


def db_close():
    print('db close conn ')
    # raise ValueError


# pass

@contextmanager
def db_full_login(login, password):
    db_login_ = None
    try:
        db_login_ = db_login(login, password)
        db_conn()
        print('do some action')
        yield db_login_
    except Exception as e:
        print(e)
    else:
        print('happy path')
    finally:
        if db_login_:
            db_close()


db_full_login(login='admin123123', password=123)
# raise KeyError('asdasdasdasd')


with db_full_login(login='admin', password=123):
    print('do some action')