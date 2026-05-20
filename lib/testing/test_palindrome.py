import pytest
from palindrome import longest_palindromic_substring


def test_basic_odd_palindrome():
    result = longest_palindromic_substring("babad")
    assert result in ["bab", "aba"]


def test_basic_even_palindrome():
    assert longest_palindromic_substring("cbbd") == "bb"


def test_single_character():
    assert longest_palindromic_substring("a") == "a"


def test_two_characters_no_palindrome():
    result = longest_palindromic_substring("ac")
    assert result in ["a", "c"]


def test_entire_string_is_palindrome():
    assert longest_palindromic_substring("racecar") == "racecar"


def test_empty_string():
    assert longest_palindromic_substring("") == ""


def test_long_even_palindrome():
    assert longest_palindromic_substring("forgeeksskeegfor") == "geeksskeeg"


def test_no_repeating_palindrome():
    result = longest_palindromic_substring("abcdef")
    assert len(result) == 1


def test_palindrome_at_end():
    assert longest_palindromic_substring("xyzmadam") == "madam"


def test_invalid_input_type():
    with pytest.raises(TypeError):
        longest_palindromic_substring(123)