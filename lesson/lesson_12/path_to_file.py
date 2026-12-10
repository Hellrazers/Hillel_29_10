import sys
import pathlib


# D:\work\Hillel_29_10\lesson\lesson_11\text.txt


with open(f'{str(pathlib.Path(__file__).parent.parent)}\\lesson_11\\text.txt') as file:
    print(file.read())


v_1 = sys.path
print(sys.path.insert(0, str(pathlib.Path(__file__).parent.parent)))