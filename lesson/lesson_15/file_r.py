#
with open('file.txt') as f:
    f1_ = (f.read())
    # print(f.read())
#
# new_f_to_r = f'new text'
# print(new_f_to_r)
# with open('file.txt', 'w') as f:
#     f.write(new_f_to_r)


with open('file.txt') as f:
    f2_ = (f.read())


print(f1_ + '1' == f2_)