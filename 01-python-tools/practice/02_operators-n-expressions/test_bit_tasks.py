# test_bit_tasks.py
from bit_tasks import is_even, is_power_of_two, count_bits, set_bit, clear_bit


def test_is_even():
    assert is_even(0) is True
    assert is_even(1) is False
    assert is_even(2) is True
    assert is_even(-3) is False
    assert is_even(-4) is True


def test_is_power_of_two():
    assert is_power_of_two(1) is True
    assert is_power_of_two(2) is True
    assert is_power_of_two(1024) is True
    assert is_power_of_two(0) is False      # x & (x - 1) == 0, но это не степень двойки
    assert is_power_of_two(3) is False
    assert is_power_of_two(12) is False
    assert is_power_of_two(-8) is False


def test_count_bits_basic():
    assert count_bits(0) == 0
    assert count_bits(1) == 1
    assert count_bits(5) == 2
    assert count_bits(255) == 8


def test_count_bits_big():
    assert count_bits(2**1000) == 1
    assert count_bits(2**1000 - 1) == 1000


def test_count_bits_against_bin():
    for x in range(256):
        assert count_bits(x) == bin(x).count("1")


def test_set_bit():
    assert set_bit(0, 0) == 1
    assert set_bit(5, 1) == 7
    assert set_bit(5, 0) == 5       # бит уже стоит: ничего не меняется
    assert set_bit(0, 10) == 1024


def test_clear_bit():
    assert clear_bit(7, 1) == 5
    assert clear_bit(5, 1) == 5     # бит уже сброшен: ничего не меняется
    assert clear_bit(1, 0) == 0
    assert clear_bit(1024, 10) == 0
