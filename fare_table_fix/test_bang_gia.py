import pytest

from bang_gia import FareTable


def test_last_with_one_fare():
    table = FareTable([5000])
    assert table.last() == 5000


def test_index_equal_to_size_raises_custom_error():
    table = FareTable([5000, 4000])
    with pytest.raises(IndexError, match="^Chỉ số ngoài phạm vi bảng giá$"):
        table.get(table.size())


def test_negative_index_raises_custom_error():
    table = FareTable([5000, 4000])
    with pytest.raises(IndexError, match="^Chỉ số ngoài phạm vi bảng giá$"):
        table.get(-1)


def test_set_last_replaces_without_changing_size():
    table = FareTable([5000, 4000])
    table.set(1, 3500)
    assert table._data == [5000, 3500]
    assert table.size() == 2
    assert table.last() == 3500
