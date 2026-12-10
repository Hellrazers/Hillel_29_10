from pathlib import Path

CONST_PATH: Path  = Path(__file__).parent
DATA_PATH: Path  = Path(CONST_PATH).joinpath('data_for_tests')

LESSON_12 = Path(CONST_PATH).joinpath('lesson', 'lesson_12', '__init__.py')
print(str(LESSON_12))