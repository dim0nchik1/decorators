import os
from datetime import datetime


def logger(func):
    def new_func(*args, **kwargs):
        result = func(*args, **kwargs)
        with open('log.log', 'a') as f:
            f.write(f'Время выполнения:{datetime.now()}\nНазвание функции: {func.__name__}\nРезультат: {result}\n{"-"*40}\n')
        return result
    return new_func


@logger
class FlatIterator:


    def __init__(self, list_of_list):
        self.list_of_list = list_of_list


    def __iter__(self):
        self.cursor = 0
        return self

    def __next__(self):
        item = sum(self.list_of_list, [])
        if len(item) == self.cursor:
            raise StopIteration

        self.cursor += 1
        return item[self.cursor - 1]




def test_1():
    path = 'log.log'
    if os.path.exists(path):
        os.remove(path)

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

         assert flat_iterator_item == check_item
    #
    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()