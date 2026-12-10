# C:\Users\DM\AppData\Local\Programs\Python\Python314\python.exe "C:/Program Files/JetBrains/PyCharm 2025.3.1.1/plugins/python-ce/helpers/pycharm/_jb_pytest_runner.py" --path D:\work\Hillel_29_10\lesson\lesson_12\unit_v2.py
# Testing started at 20:51 ...
# Launching pytest with arguments D:\work\Hillel_29_10\lesson\lesson_12\unit_v2.py --no-header --no-summary -q in D:\work\Hillel_29_10
#
# ============================= test session starts =============================
# collecting ... collected 4 items
#
# lesson/lesson_12/unit_v2.py::TestUsersPositive::test_user_get_by_id
# lesson/lesson_12/unit_v2.py::TestUsersPositive::test_user_update_by_id
# lesson/lesson_12/unit_v2.py::TestUsersNegative::test_user_get_by_id_404
# lesson/lesson_12/unit_v2.py::TestUsersNegative::test_user_post_by_id_409
#
# ============================== 4 passed in 0.07s ==============================
# PASSED [ 25%]--------------setup--------------
# POST /user/, paylod:{name: Oleksii, age:15}
# {'id': 1, 'name': 'Oleksii', 'age': 15}
# GET /user/1
# respose
# --------------setup--------------
# DELETE /user/1, paylod:(name: Oleksii, age:15)
# PASSED [ 50%]--------------setup--------------
# POST /user/, paylod:{name: Oleksii, age:15}
# PUT /user/1, paylod:{'name': 'Ivan', 'age': 25}
# --------------setup--------------
# DELETE /user/1, paylod:(name: Oleksii, age:15)
# PASSED [ 75%]--------------setup--------------
# GET /users
# [{'id': 1, 'name': 'Oleksii', 'age': 15}, {'id': 2, 'name': 'Oleksii123', 'age': 15}, {'id': 3, 'name': 'Oleksi123123i', 'age': 15}]
# GET /user/123123123123
# respose
# PASSED [100%]--------------setup--------------
# GET /users
# [{'id': 1, 'name': 'Oleksii', 'age': 15}, {'id': 2, 'name': 'Oleksii123', 'age': 15}, {'id': 3, 'name': 'Oleksi123123i', 'age': 15}]
# POST /user/, paylod:name: Oleksii, age:15
# status:409, massage: CONGLICT
#
# Process finished with exit code 0
