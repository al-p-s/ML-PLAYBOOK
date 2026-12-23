import pytest
from iter_tasks import first_negative_index, take


def test_first_negative_index():
    assert first_negative_index([3, 0, -2, -5]) == 2
    assert first_negative_index([-10, 1, 2]) == 0
    assert first_negative_index([1, 2, 3]) is None
    assert first_negative_index([]) is None


def test_first_negative_index_is_lazy():
    it = iter([5, -1, 2, 3])
    assert first_negative_index(it) == 1
    assert next(it) == 2  # итератор остановился сразу после -1


def test_take_basic():
    assert take([1, 2, 3, 4], 2) == [1, 2]
    assert take(range(10**9), 3) == [0, 1, 2]
    assert take([1, 2], 5) == [1, 2]
    assert take([], 3) == []


def test_take_with_none_values():
    assert take(iter([None, 1, None]), 5) == [None, 1, None]


def test_take_is_strictly_lazy():
    it = iter([10, 20, 30, 40])
    assert take(it, 0) == []
    assert take(it, 2) == [10, 20]
    assert next(it) == 30  # 30 не было «съедено» лишним шагом
    