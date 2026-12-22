import pytest

from func_tasks import append_to, make_average, make_multipliers, merge


def test_append_to_existing():
    lst = []  # пустой, но переданный: должен измениться именно он
    assert append_to(1, lst) is lst
    assert lst == [1]


def test_append_to_copy():
    lst = [1]
    result = append_to(2, lst, copy=True)
    assert result == [1, 2]
    assert lst == [1]
    assert result is not lst


def test_append_to_default_does_not_accumulate():
    assert append_to(5) == [5]
    assert append_to(6) == [6]
    assert append_to(7, copy=True) == [7]


def test_append_to_copy_is_keyword_only():
    with pytest.raises(TypeError):
        append_to(1, [], True)


def test_merge_order_and_overrides():
    a, b = {"x": 1, "y": 2}, {"y": 3}
    assert merge(a, b, z=9) == {"x": 1, "y": 3, "z": 9}
    assert merge(a, b, y=0) == {"x": 1, "y": 0}
    assert a == {"x": 1, "y": 2}
    assert b == {"y": 3}


def test_merge_empty_and_single():
    assert merge() == {}
    a = {"x": 1}
    result = merge(a)
    assert result == a
    assert result is not a


def test_merge_any_keyword_name():
    assert merge({"x": 1}, configs=2) == {"x": 1, "configs": 2}


def test_average():
    add = make_average()
    assert add(10) == 10
    assert add(20) == 15
    assert add(0) == 10


def test_average_independent():
    first, second = make_average(), make_average()
    first(100)
    assert second(2) == 2


def test_multipliers():
    funcs = make_multipliers(4)
    assert [f(10) for f in funcs] == [0, 10, 20, 30]


def test_multipliers_empty():
    assert make_multipliers(0) == []
