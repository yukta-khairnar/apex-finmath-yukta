import pytest

from apex_finmath.ltv import loan_to_value_pct


def test_ltv_is_a_percentage():
    assert loan_to_value_pct(800_000, 1_000_000) == 80.0


def test_ltv_of_a_zero_loan_is_zero():
    assert loan_to_value_pct(0, 500_000) == 0.0


def test_ltv_rejects_a_non_positive_property_value():
    with pytest.raises(ValueError):
        loan_to_value_pct(100, 0)
