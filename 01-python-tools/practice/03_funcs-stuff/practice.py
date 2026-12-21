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

log = []

def record(msg):
    log.append(msg)

record("a"); record("b")
print(log)
