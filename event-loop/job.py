import abc
from datetime import datetime
from typing import Union, List, Any


class Job(abc.ABC):
    """
    Базовый класс задач.
    name - имя задания, должно быть уникальным (обязательный параметр)
    start_at - дата запуска задания (опциональный параметр)
    max_working_time - дата окончания выполнения задания(опциональный параметр)
    tries - количество перезапусков в случае ошибки (опциональный параметр)
    dependencies - зависимости от других заданий (опциональный параметр)
    """

    def __init__(
            self,
            name: str,
            start_at: datetime = datetime.now(),
            max_working_time: Union[datetime, int] = -1,
            tries: int = 0,
            dependencies: List[str] = [],
            priority: float = float('inf')
    ):
        self.name = name
        self.start_at = start_at
        self.max_working_time = max_working_time
        self.tries = tries
        self.dependencies = dependencies
        self.priority = priority
        self.done = False

    @abc.abstractmethod
    def run(self, state) -> Any:
        pass

    def __repr__(self):
        return (
            f' Задание - {self.name} \n'
            f' запустить в - {self.start_at} \n'
            f' зависимости - {self.dependencies} \n'
            f' попыток перезапуска - {self.tries} \n'
        )


class ReadFile(Job):
    """Класс для чтения данных из файла."""
    def __init__(
            self,
            name: str,
            file_name: str,
            start_at: datetime = datetime.now(),
            max_working_time: Union[datetime, int] = -1,
            tries: int = 0,
            dependencies: List[str] = [],
            priority: float = float('inf'),
    ):
        super().__init__(
            name,
            start_at,
            max_working_time,
            tries,
            dependencies,
            priority
        )
        self.file_name = file_name

    def run(self, state) -> Any:
        with open(self.file_name) as file:
            state['input_data'] = file.read()
        self.done = True


class StringCapitalizer(Job):
    """Класс делающий первую букву слова большой."""
    def run(self, state) -> Any:
        data_to_strip = state['input_data']
        state['output_data'] = ''
        for line in data_to_strip.split('\n'):
            tmp = []
            for word in line.split(','):
                tmp.append(word.strip()[0].upper() + word.strip()[1:])
            state['output_data'] = state['output_data'] + ' '.join(tmp) + '\n'
        state['output_data'] = state['output_data'][:-1]
        self.done = True


class WriteFile(Job):
    """Класс для записи данных в файл."""
    def __init__(
            self,
            name: str,
            file_name: str,
            start_at: datetime = datetime.now(),
            max_working_time: Union[datetime, int] = -1,
            tries: int = 0,
            dependencies: List[str] = [],
            priority: float = float('inf'),
    ):
        super().__init__(
            name,
            start_at,
            max_working_time,
            tries,
            dependencies,
            priority
        )
        self.file_name = file_name

    def run(self, state) -> Any:
        with open(self.file_name, 'a+') as file:
            file.write(state['output_data'])
        self.done = True
