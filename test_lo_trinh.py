import pytest
from lo_trinh import Route


def test_insert_empty_route():
    route = Route()
    route.insert(0, "Đón khách")
    assert route.stops() == ["Đón khách"]
    assert len(route) == 1
    assert route.moves == 0


def test_insert_when_full_triggers_resize():
    route = Route()
    for stop in ("A", "B", "C", "D"):
        route.append(stop)
    assert route._capacity == 4
    route.insert(2, "X")
    assert route.stops() == ["A", "B", "X", "C", "D"]
    assert route._capacity == 8
    assert route.moves == 2
    assert route.copies == 7


def test_insert_negative_indices():
    route = Route()
    for stop in ("A", "B", "C"):
        route.append(stop)
    route.insert(-1, "D")
    assert route.stops() == ["A", "B", "D", "C"]
    route.insert(-99, "Start")
    assert route.stops() == ["Start", "A", "B", "D", "C"]


def test_insert_overflow_index():
    route = Route()
    for stop in ("A", "B"):
        route.append(stop)
    route.insert(99, "C")
    assert route.stops() == ["A", "B", "C"]
    assert len(route) == 3
    assert route.moves == 0
