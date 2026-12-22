"""Практика: функции. Сигнатуры подбери сам, они часть задания.

Замени `(*args, **kwargs)` на свою сигнатуру и напиши тело.

1. append_to(item, bucket, copy)
   - bucket не передан: вернуть новый список с item;
   - bucket передан: добавить item в него же и вернуть его;
   - copy=True: bucket не менять, вернуть новый список;
   - bucket необязателен, copy передаётся только по имени.

2. merge(<любое число словарей>, <любые именованные аргументы>)
   - вернуть новый словарь: поздние перекрывают ранние, именованные перекрывают всё;
   - исходные словари не менять.

3. make_average()
   - вернуть функцию add(x), которая возвращает среднее всех переданных ей чисел;
   - числа не хранить в контейнере: память O(1), вызов O(1) (считаем числа небольшими);
   - без global; у каждого make_average() своё состояние.

4. make_multipliers(n)
   - вернуть список из n функций, i-я умножает аргумент на i.
"""


def append_to(item, bucket = None, *, copy = False):

    if bucket is None:
        bucket = []
    elif copy:
        bucket = bucket.copy()

    bucket.append(item)
    return bucket

lst = [[1]]
result = append_to(2, lst, copy=True)
result[0].append(99)
print(lst)

def merge(*dicts, **kwargs):

    new_dict = {}
    dicts = [*dicts, kwargs]

    for dic in dicts:
        new_dict.update(dic)

    return new_dict


def make_average():

    cnt = 0
    summ = 0
    def add(x):

        nonlocal cnt
        nonlocal summ

        cnt += 1
        summ += x
        return summ/cnt
    
    return add


def make_multipliers(n):

    funcs = []
    def make_multiplier(m):
        def multiply(x):
    
            return m*x
        
        return multiply
    for i in range(n):
        
        funcs.append(make_multiplier(i))

    return funcs
