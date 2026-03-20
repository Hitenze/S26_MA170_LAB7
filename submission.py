"""
MATH 170 - Lab 07 (Basic): Python Fundamentals Review
Spring 2026

Instructions:
1. Implement each function below.
2. Use only pure Python — no NumPy, no imports needed.
3. Run test_submission.py to verify your code.
"""


def multiply_all(lst: list) -> int:
    """
    Return the product of all numbers in a list.

    Parameters
    ----------
    lst : list
        A list of numbers. May be empty.

    Returns
    -------
    int
        The product. Return 1 for an empty list.

    Examples
    --------
    >>> multiply_all([2, 3, 4])
    24
    >>> multiply_all([])
    1
    """
    # TODO: Start with result = 1, then loop with: for x in lst:
    pass


def sum_digits(n: int) -> int:
    """
    Return the sum of the digits of a non-negative integer.

    Parameters
    ----------
    n : int
        A non-negative integer.

    Returns
    -------
    int
        The sum of all digits in n.

    Examples
    --------
    >>> sum_digits(123)
    6
    >>> sum_digits(0)
    0
    """
    # TODO: Use a while n > 0: loop with % 10 and // 10
    pass


def is_sorted(lst: list) -> bool:
    """
    Check whether a list is in non-decreasing order.

    Parameters
    ----------
    lst : list
        A list of comparable elements.

    Returns
    -------
    bool
        True if lst[i] <= lst[i+1] for all consecutive pairs, False otherwise.
        An empty list or single-element list is considered sorted.

    Examples
    --------
    >>> is_sorted([1, 2, 2, 5])
    True
    >>> is_sorted([3, 1, 2])
    False
    """
    # TODO: Use for i in range(len(lst) - 1): and compare lst[i] with lst[i+1]
    pass


def char_freq(s: str) -> dict:
    """
    Return a dictionary mapping each character in s to its frequency.

    Parameters
    ----------
    s : str
        Any string (may be empty).

    Returns
    -------
    dict
        Keys are characters, values are counts.

    Examples
    --------
    >>> char_freq("abba")
    {'a': 2, 'b': 2}
    >>> char_freq("")
    {}
    """
    # TODO: Start with freq = {}, loop with for ch in s:, use "if ch in freq:"
    pass


def interleave(a: list, b: list) -> list:
    """
    Merge two lists by alternating elements: [a[0], b[0], a[1], b[1], ...].

    If one list is longer, append remaining elements at the end.

    Parameters
    ----------
    a : list
        First list.
    b : list
        Second list.

    Returns
    -------
    list
        The interleaved result.

    Examples
    --------
    >>> interleave([1, 2, 3], [10, 20, 30])
    [1, 10, 2, 20, 3, 30]
    >>> interleave([1, 2], [10, 20, 30, 40])
    [1, 10, 2, 20, 30, 40]
    """
    # TODO: Loop up to the length of the shorter list, then append leftovers
    pass


def collatz_steps(n: int) -> int:
    """
    Count the number of steps to reach 1 in the Collatz sequence.

    The Collatz rule: if n is even, divide by 2; if n is odd, multiply
    by 3 and add 1. Repeat until n reaches 1.

    Parameters
    ----------
    n : int
        A positive integer (n >= 1).

    Returns
    -------
    int
        The number of steps to reach 1. If n is already 1, return 0.

    Examples
    --------
    >>> collatz_steps(1)
    0
    >>> collatz_steps(6)
    8
    """
    # TODO: Use a while loop with if/else for even/odd
    pass


def most_common(lst: list) -> object:
    """
    Return the most frequently occurring element in a non-empty list.

    If there is a tie, return any one of the most frequent elements.

    Parameters
    ----------
    lst : list
        A non-empty list of elements.

    Returns
    -------
    object
        The element that appears most often.

    Examples
    --------
    >>> most_common([1, 2, 2, 3])
    2
    >>> most_common(["a", "b", "a"])
    'a'
    """
    # TODO: Count elements with a dict, then find the key with the highest value
    pass


def pascal_row(n: int) -> list:
    """
    Return the nth row of Pascal's triangle (0-indexed).

    Row 0 is [1], row 1 is [1, 1], row 2 is [1, 2, 1], etc.
    Each interior element equals the sum of the two elements above it.

    Parameters
    ----------
    n : int
        Row index (n >= 0).

    Returns
    -------
    list
        The nth row as a list of integers.

    Examples
    --------
    >>> pascal_row(0)
    [1]
    >>> pascal_row(4)
    [1, 4, 6, 4, 1]
    """
    # TODO: Start with [1], build each successive row from the previous one
    pass
