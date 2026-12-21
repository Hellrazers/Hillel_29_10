
from pathlib import Path

# Шлях до батьківської директорії
parent_dir = Path(__file__).parent.parent

# Отримання списку директорій
directories = [d for d in parent_dir.iterdir() if d.is_dir()]

# Виведення списку директорій
print("Список директорій:")
for directory in directories:
    print(directory)


files = [f for f in parent_dir.iterdir() if f.is_file()]

# Виведення списку всіх файлів
print("Список всіх файлів:")
for file in files:
    print(file)


parent_dir_2 = Path(__file__).parent
files_with_extension = [f for f in parent_dir_2.iterdir() if f.suffix == '.py']
print(files_with_extension)


print(parent_dir_2 / 'asdasd.py')
print(parent_dir_2.joinpath('asdasd.py'))

# Вказуємо шлях до нової директорії
new_directory = Path(__file__).parent / 'new_directory'

# Створюємо нову директорію зі зазначеними параметрами
new_directory.mkdir(mode=0o777, parents=True, exist_ok=True)

print("Директорія створена успішно!")