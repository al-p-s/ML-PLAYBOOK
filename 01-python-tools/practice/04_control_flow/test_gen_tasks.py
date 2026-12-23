import inspect
import pytest
from gen_tasks import batches, flatten, running_mean


def test_batches_basic():
    assert inspect.isgeneratorfunction(batches)
    assert list(batches([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(batches([1, 2, 3, 4], 2)) == [[1, 2], [3, 4]]
    assert list(batches([1], 5)) == [[1]]
    assert list(batches([], 3)) == []


def test_batches_is_lazy():
    g = batches(range(10**9), 3)
    assert next(g) == [0, 1, 2]
    assert next(g) == [3, 4, 5]


def test_flatten_basic():
    assert inspect.isgeneratorfunction(flatten)
    assert list(flatten([[1, 2], [], [3, 4]])) == [1, 2, 3, 4]
    assert list(flatten([])) == []


def test_flatten_lazy_nested():
    nested = (range(i) for i in range(4))  # [], [0], [0, 1], [0, 1, 2]
    g = flatten(nested)
    assert next(g) == 0
    assert next(g) == 0
    assert next(g) == 1


def test_running_mean_basic():
    assert inspect.isgeneratorfunction(running_mean)
    assert list(running_mean([10, 20, 30])) == pytest.approx([10.0, 15.0, 20.0])
    assert list(running_mean([5])) == pytest.approx([5.0])
    assert list(running_mean([])) == []


def test_running_mean_is_lazy():
    g = running_mean(range(1, 10**9))
    assert next(g) == pytest.approx(1.0)
    assert next(g) == pytest.approx(1.5)
    assert next(g) == pytest.approx(2.0)
