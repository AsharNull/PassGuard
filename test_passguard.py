
from passguard import (
    check_length,
    check_lowercase,
    check_uppercase,
    check_digits,
    check_symbols,
    calculate_entropy,
    check_common_password,
    check_year,
    check_keyboard_sequence,
    check_repeated_characters,
    evaluate_password
)


def test_weak_length():
    assert check_length("abc") == 0


def test_medium_length():
    assert check_length("abcdefgh") == 1


def test_long_length():
    assert check_length("abcdefghijklmnop") == 3


def test_lowercase():
    assert check_lowercase("hello") is True


def test_uppercase():
    assert check_uppercase("HELLO") is True


def test_digits():
    assert check_digits("12345") is True


def test_symbols():
    assert check_symbols("hello!") is True


def test_entropy():
    assert calculate_entropy("abc123") > 0


def test_year_detection():
    assert check_year("Password2024!") is True


def test_keyboard_detection():
    assert check_keyboard_sequence("qwerty123!") is True


def test_repeated_characters():
    assert check_repeated_characters("Abc111xyz!") is True


def test_common_password():
    assert check_common_password("Password2024!") is True


def test_evaluate_password():
    score, strength, checks, entropy = evaluate_password(
        "Password2024!"
    )

    assert strength == "Weak"
    assert checks["Year pattern"] is False
    assert entropy > 0
