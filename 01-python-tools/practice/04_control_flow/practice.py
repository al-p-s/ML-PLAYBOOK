# nums = []
# for x in nums:
#     if x < 0:
#         print("Нашли отрицательное:", x)
#         break
# else:
#     print("Отрицательных нет")


# def count_up(n):
#     print("START")
#     i = 0
#     while i < n:
#         yield i
#         i += 1
#     print("END")

# g = count_up(2)
# print(next(g))
# print(next(g))
# print(next(g))

# squares_list = [x * x for x in range(10_000_000)]
# squares_gen = (x * x for x in range(10_000_000))

# total = sum(squares_gen)
# count = sum(1 for _ in squares_gen)

# print(total, count)

def read_lines():
    for i in range(3):
        print("read", i)
        yield f"line-{i}"

def clean_lines(lines):
    for line in lines:
        print("clean", line)
        yield line.upper()

pipeline = clean_lines(read_lines())
for item in pipeline:
    print("got", item)

