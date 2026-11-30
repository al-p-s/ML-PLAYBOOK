def add(item, bucket=[]):
    print(id(bucket))
    bucket.append(item)
    return bucket

print(add(1))

print(add.__defaults__)


import time

def stamp(t=time.time()):
    return t

print(stamp())
time.sleep(2)
print(stamp())

