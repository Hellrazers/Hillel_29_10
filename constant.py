from pathlib import Path

CON_PATH: Path  = Path(__file__).parent

DATA_PATH: Path  = Path(CON_PATH).joinpath('data_for_tests')

LESSON_12 = Path(CON_PATH).joinpath('lesson', 'lesson_12', '__init__.py')
