from submission import (
    multiply_all,
    sum_digits,
    is_sorted,
    char_freq,
    interleave,
    collatz_steps,
    most_common,
    pascal_row,
)


# ── multiply_all ────────────────────────────────────────────


def test_multiply_all_basic():
    assert multiply_all([2, 3, 4]) == 24
    assert multiply_all([5]) == 5


def test_multiply_all_empty():
    assert multiply_all([]) == 1


def test_multiply_all_with_zero():
    assert multiply_all([1, 2, 0, 4]) == 0


# ── sum_digits ──────────────────────────────────────────────


def test_sum_digits_basic():
    assert sum_digits(123) == 6
    assert sum_digits(9) == 9


def test_sum_digits_zero():
    assert sum_digits(0) == 0


def test_sum_digits_large():
    assert sum_digits(9999) == 36


# ── is_sorted ───────────────────────────────────────────────


def test_is_sorted_true():
    assert is_sorted([1, 2, 3, 4])
    assert is_sorted([1, 1, 2, 3])


def test_is_sorted_false():
    assert not is_sorted([3, 1, 2])
    assert not is_sorted([1, 2, 1])


def test_is_sorted_edge():
    assert is_sorted([])
    assert is_sorted([42])


# ── char_freq ───────────────────────────────────────────────


def test_char_freq_basic():
    result = char_freq("abba")
    assert result == {"a": 2, "b": 2}


def test_char_freq_empty():
    assert char_freq("") == {}


def test_char_freq_spaces():
    result = char_freq("a b a")
    assert result == {"a": 2, " ": 2, "b": 1}


# ── interleave ──────────────────────────────────────────────


def test_interleave_same_length():
    assert interleave([1, 2, 3], [10, 20, 30]) == [1, 10, 2, 20, 3, 30]


def test_interleave_different_length():
    assert interleave([1, 2], [10, 20, 30, 40]) == [1, 10, 2, 20, 30, 40]
    assert interleave([1, 2, 3], [10]) == [1, 10, 2, 3]


def test_interleave_empty():
    assert interleave([], [1, 2, 3]) == [1, 2, 3]
    assert interleave([], []) == []


# ── collatz_steps ───────────────────────────────────────────


def test_collatz_steps_one():
    assert collatz_steps(1) == 0


def test_collatz_steps_known():
    assert collatz_steps(6) == 8
    assert collatz_steps(10) == 6


def test_collatz_steps_power_of_two():
    assert collatz_steps(8) == 3  # 8 -> 4 -> 2 -> 1


# ── most_common ─────────────────────────────────────────────


def test_most_common_basic():
    assert most_common([1, 2, 2, 3]) == 2


def test_most_common_strings():
    assert most_common(["a", "b", "a"]) == "a"


def test_most_common_single():
    assert most_common([7]) == 7


# ── pascal_row ──────────────────────────────────────────────


def test_pascal_row_zero():
    assert pascal_row(0) == [1]


def test_pascal_row_small():
    assert pascal_row(1) == [1, 1]
    assert pascal_row(4) == [1, 4, 6, 4, 1]


def test_pascal_row_larger():
    assert pascal_row(6) == [1, 6, 15, 20, 15, 6, 1]
