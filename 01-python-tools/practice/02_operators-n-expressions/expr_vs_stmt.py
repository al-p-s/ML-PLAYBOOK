# x = 5
# print(5)
# print(x)
# print(len("abc"))
# print([1, 2, 3])
# print(x + 1)
# print(x > 3)

# x = [3, 1, 2]
# print(x.sort())
# print(x.append(4))

# def f():
#     pass

# print(f())
# print(type(f()))

# x = [3, 1, 2]
# x = x.sort()
# print(x[0])

# idx = 0
# for _ in range(5):
#     idx = (idx - 1) % 12
#     print(idx)

# print(5.75 % -1)
# print(-5.75 % -1)

# print(1 < 2 < 3)
# print(1 < 3 < 2)
# print(3 < 2 > 1 == 1)
# print(False < 1)

def show(v):
    print("вычислено:", v)
    return v

def add(item, bucket=[]):
    bucket.append(item)
    return bucket

def f(x, n=0):
    n += 1
    return n

# print(f(1), f(2))
# print(add.__defaults__[0] is add(4))

# print(1 == 1.0)
# print(1 is 1.0)
# print(type(1), type(1.0))
# print(id(1) == id(1.0))

# x = int("1000")
# y = int("1000")
# print(x is y)

# big = 2**53 + 1
# import math
# print(float(2**53), float(2**53 + 1), float(2**53 + 2))
# print(math.ulp(1.0), math.ulp(1e15), math.ulp(2.0**49))
# print(math.ulp(1024.0) == 2**-42)
# print(float(2**53 + 3) == 2**53 + 4)

# x = [1, 2]
# print(x.__iadd__([3]) is x)

# t = (1, 2)
# print(hasattr(t, "__iadd__"))
# print(hasattr(t, "__add__"))


# c = [1, 2]
# c += (3, 4)
# print(c)
# d = [1, 2]
# d += "ab"
# print(d)
# e = [1, 2]
# e = e + (3, 4)


# def show(v):
#     print("вычислено:", v)
#     return v

# x = show(5) or show(6)
# y = res if (res := show(5)) else show(6)

# print(n := 5)
# print(n)

# data = [1, 2, 3]
# if count := len(data) > 2:
#     print(count)

print(5 & 3, 5 | 3, 5 ^ 3, ~5)
print(bin(5), bin(~5), bin(~~5))
print(0b01 & 0b10, 0b01 and 0b10)

print(7 >> 1, -7 >> 1, bin(7 >> 1), bin(-7 >> 1))
print(7 // 2, -7 // 2)

x = -4
print(x & 1)

