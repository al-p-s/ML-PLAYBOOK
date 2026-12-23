
def first_negative_index(nums):
    for index, num in enumerate(nums):
        if num < 0:
            return index
    return None

def take(iterable, n):
    lst = []
    if n <= 0:
        return lst
    for elem in iterable:
        lst.append(elem)
        if len(lst) == n:
            break
    return lst

