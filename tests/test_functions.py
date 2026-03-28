from functions import double_number, is_positive, count_vowels, find_max

def test_double_positiv():
    assert double_number(4) == 8

def test_double_negative():
    assert double_number(-3) == -6

def test_double_zero():
    assert double_number(0) == 0

def test_is_postive_true():
    assert is_positive(5) is True

def test_is_positive_zero():
    assert is_positive(0) is False

def test_is_positive_negative():
    assert is_positive(-3) is False

def test_count_vowels_normal():
    assert count_vowels("hello") == 2

def test_count_vowels_none():
    assert count_vowels("") == 0

def test_count_vowels_mixed_case():
    assert count_vowels("ApplE") == 2

def test_find_max_normal():
    assert find_max([1, 5, 3]) == 5

def test_find_max_negative():
    assert find_max([-10, -3, -50]) == -3

def test_find_max_empty():
    assert find_max([]) is None