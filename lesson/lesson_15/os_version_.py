import os
import sys

from constant import CON_PATH

base_dir = CON_PATH
# print(os.getcwd())

for k in os.walk(base_dir):
    path_to_dir = k[0]
    list_of_dir = k[1]
    list_of_file = k[2]
    # if '.git' in path_to_dir:
    #     continue
    # elif '.pytest_cache' in path_to_dir:
    #     continue
    # elif '.pytest' in path_to_dir:
    #     continue
    # elif '.venv' in path_to_dir:
    #     continue
    # elif '.idea' in path_to_dir:
    #     continue
    # elif '.__pycache__' in path_to_dir:
    #     continue

    if path_to_dir.count('lesson') != 0 and path_to_dir.count('__pycache__') == 0 :
        for k in list_of_file:
            print(f'{path_to_dir}\\{k}')

    else:
        continue


# os.mkdir('new_dir')
# r = os.system("mkdir new_dir_in")
# print(r)
# sys.stdin("mkdir new_dir_in_2")