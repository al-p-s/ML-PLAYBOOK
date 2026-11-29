# test_expr_tasks.py
from expr_tasks import in_range, ring_prev, first_or_default, safe_div

def test_in_range():
    assert in_range(5, 0, 10) is True
    assert in_range(10, 0, 10) is False
    assert in_range(-1, 0, 10) is False
    assert in_range(0, 0, 10) is True

def test_ring_prev():
    assert ring_prev(0, 12) == 11
    assert ring_prev(5, 12) == 4

def test_first_or_default():
    assert first_or_default([], "x") == "x"
    assert first_or_default([0], "x") == 0
    assert first_or_default(["", 1], "x") == ""

def test_safe_div():
    assert safe_div(7, 2) == 3.5
    assert safe_div(1, 0) == 0
