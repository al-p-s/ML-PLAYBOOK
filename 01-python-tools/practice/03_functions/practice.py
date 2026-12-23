# def add(item, bucket = None):
#     bucket = [] if bucket is None else bucket
#     bucket.append(item)
#     return bucket

# test_bucket = []
# print(add(1))
# print(add(2))

# def f1(n=0):
#     n += 1
#     return n

# def f2(bucket=[]):
#     print(id(bucket))
#     bucket += [1]
#     print(id(bucket))
#     return bucket

# x = 10

# def g():
#     print("вошли")
#     x = x + 1

# print("def выполнен")
# g()

def add(item, bucket=[]):     # ловушка: один список на все вызовы
    bucket.append(item)
    return bucket

print(add(1), add(2))
