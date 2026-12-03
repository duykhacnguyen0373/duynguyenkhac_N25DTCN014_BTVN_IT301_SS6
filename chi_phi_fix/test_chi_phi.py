import pytest

from chi_phi import shift_cost, queue_cost


def test_empty_list_pop_index_is_invalid():
    with pytest.raises(ValueError, match="^chỉ số không hợp lệ$"):
        shift_cost("pop", 0, 0)


def test_pop_at_negative_n_is_first_element():
    assert shift_cost("pop", 6, -6) == 5


def test_insert_very_negative_index_is_clamped_to_zero():
    assert shift_cost("insert", 6, -99) == 6


def test_queue_cost_caps_k_at_n():
    assert queue_cost(5, 8) == 10
