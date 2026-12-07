
def fn_1():
    try:
        return 1 / 0
    except Exception as e:
        print(e)
        return 0
    finally:
        print('я буду виконуватись завжди ')



print(fn_1())

