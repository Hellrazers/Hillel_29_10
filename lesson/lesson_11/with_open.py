from lesson.lesson_11.raise_errrors import db_login, db_close

# file_open = open('text.txt', mode='r', encoding='utf-8')
# # file_2 = open('text.txt', mode='w', encoding='utf-8')
# cnt = file_open.read()
# print(cnt)
# print(file_open.read())
# file_open.close()
# # file_2.close()

with open('text.txt', mode='r', encoding='utf-8') as f:
    print(f.read())

# with open('text.txt', mode='r', encoding='utf-8') as f:
    # raise NotImplementedError
    # raise ValueError


class OpenCloseFile:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        file = open(self.filename, mode=self.mode, encoding='utf-8')

        self.file = file
        print('Відкриваю файл')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print('закриваю файл')
        self.file.close()

    def read(self):
        print(self.file.read())




class DBConnetion:
    def select_to_table(self):
        print('''SELECT * FROM TABLE''')

    def __init__(self, login, password):
        self.login = login
        self.password = password
        self.is_login = None
        self.conn = None

    def __exit__(self, exc_type, exc_val, exc_tb):
        db_close()

    def __enter__(self):
        self.is_login = db_login(self.login, self.password)
        self.conn = True
        return self


#


# with OpenCloseFile('text.txt', 'r+') as f:
#     raise NotImplementedError

with DBConnetion(login='admin', password=123) as db_conn:
    db_conn.select_to_table()



