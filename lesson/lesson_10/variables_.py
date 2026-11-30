

var_1 = 1


# class Asd1:
#     var_1 = 'class 1'
#
#
# class Asd2:
#     var_1 = 'class 2'


# print(Asd1.var_1)
# print(Asd2.var_1)
# print(var_1)

def new_f():
    # var_1 = '222'
    def new_1():
        new_v = True
        global var_1
        var_1 += 1
        print(f'Hello {var_1}')
    new_1()
    print(var_1)
    # print(new_v)
# print(var_1)
new_f()
# new_1()