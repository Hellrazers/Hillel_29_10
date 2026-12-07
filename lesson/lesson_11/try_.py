


a = 15
b = '0'

try:
    # [1,2][123]
    # result_ = a / b
    # print(result_)
    raise ZeroDivisionError('Моя кастомна помилка назва')
#
except ZeroDivisionError as e:
    result_  = a / 1
# except TypeError:
#     result_ = int(a) / int(b)
except Exception as e:
    print(e)
    result_ = "Якісь не очевидні помилки"


print(result_)



def func(v_1, v_2):
    try:
        return v_1 / v_2
    except ZeroDivisionError as e:
        print(e)


# func(1, '0')