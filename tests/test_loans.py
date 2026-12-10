import pytest

from apex_finmath.loans import emi


def test_emi_twenty_year_home_loan():
    assert emi(1_000_000, 8.0, 240) == 8364.40


def test_emi_one_year_personal_loan():
    assert emi(50_000, 10.0, 12) == 4395.79


def test_emi_zero_rate_is_plain_division():
    assert emi(12_000, 0, 12) == 1000.0


def test_emi_rejects_non_positive_principal():
    with pytest.raises(ValueError):
        emi(0, 8.0, 12)
