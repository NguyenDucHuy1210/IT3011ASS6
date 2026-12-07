import pytest
from hang_cho_vong import KitchenQueue


def test_capacity_invalid():
    for value in [0, -1, 1.5, "3", True]:
        with pytest.raises(ValueError, match="Sức chứa phải là số nguyên dương"):
            KitchenQueue(value)


def test_enqueue_until_full():
    q = KitchenQueue(3)
    assert [q.enqueue(x) for x in ["A", "B", "C", "D"]] == [True, True, True, False]
    assert q.to_list() == ["A", "B", "C"]
    assert q.size() == 3
    assert q.is_full()


def test_dequeue_empty_and_peek_empty():
    q = KitchenQueue(2)
    assert q.dequeue() is None
    assert q.peek() is None
    assert q.size() == 0


def test_wrap_around():
    q = KitchenQueue(3)
    for x in ["A", "B", "C"]:
        assert q.enqueue(x)
    assert q.dequeue() == "A"
    assert q.dequeue() == "B"
    assert q.enqueue("D")
    assert q.enqueue("E")
    assert q.to_list() == ["C", "D", "E"]
    assert q.dequeue() == "C"
    assert q.dequeue() == "D"
    assert q.dequeue() == "E"
    assert q.to_list() == []
    assert all(x is None for x in q._data)


def test_capacity_one_repeated_operations():
    q = KitchenQueue(1)
    for i in range(10):
        assert q.enqueue(i)
        assert not q.enqueue(i + 1)
        assert q.peek() == i
        assert q.dequeue() == i
        assert q.dequeue() is None
        assert q.to_list() == []


def test_to_list_does_not_change_queue():
    q = KitchenQueue(3)
    q.enqueue("A")
    q.enqueue("B")
    assert q.to_list() == ["A", "B"]
    assert q.to_list() == ["A", "B"]
    assert q.dequeue() == "A"


def test_large_number_of_operations():
    q = KitchenQueue(40)
    for i in range(200000):
        assert q.enqueue(i)
        assert q.dequeue() == i
    assert q.size() == 0
    assert all(x is None for x in q._data)
