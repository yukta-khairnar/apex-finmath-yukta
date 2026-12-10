import pytest

from apex_finmath.ratios import cost_to_income_pct, nim_pct, npa_pct


def test_nim_is_annualised_from_monthly_figures():
    assert nim_pct(100, 40, 15_000) == 4.8


def test_cost_to_income_uses_net_interest_plus_fees():
    assert cost_to_income_pct(45, 60, 10) == 64.29


def test_npa_percentage_of_gross_advances():
    assert npa_pct(500, 10_000) == 5.0


@pytest.mark.parametrize("call", [lambda: nim_pct(1, 1, 0), lambda: npa_pct(1, 0), lambda: cost_to_income_pct(1, 0, 0)])
def test_ratios_reject_a_zero_denominator(call):
    with pytest.raises(ValueError):
        call()
