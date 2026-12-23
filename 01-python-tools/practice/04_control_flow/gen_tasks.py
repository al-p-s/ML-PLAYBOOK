
def batches(iterable, batch_size):
    batch = []
    for elem in iterable:
        batch.append(elem)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


def flatten(nested):
    for sub_iter in nested:
        yield from sub_iter


def running_mean(nums):
    cntr = 0
    summ = 0
    for num in nums:
        cntr += 1
        summ += num
        yield summ/cntr

