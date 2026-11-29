def is_even(x):
    return x & 1 == 0

def is_power_of_two(x):
    return (x & (x - 1) == 0) if (x > 0) else False

def count_bits(x):
    c = 0
    while x != 0:
        x = x & (x - 1)
        c += 1
    return c


def set_bit(x, i):
    return x | (1 << i)


def clear_bit(x, i):
    return x & (~(1 << i))
