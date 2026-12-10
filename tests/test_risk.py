import pytest

from apex_finmath.risk import ecl, hist_var, stage


@pytest.mark.parametrize("dpd, expected", [(0, 1), (30, 1), (31, 2), (90, 2), (91, 3)])
def test_stage_boundaries(dpd, expected):
    assert stage(dpd) == expected


def test_ecl_stage_1_uses_the_twelve_month_pd():
    assert ecl(1_000_000, 0.02, 0.45, 0) == 9_000.0


def test_ecl_stage_2_triples_the_pd():
    assert ecl(1_000_000, 0.02, 0.45, 45) == 27_000.0


def test_ecl_stage_2_caps_the_pd_at_one():
    assert ecl(1_000_000, 0.5, 0.45, 45) == 450_000.0


def test_ecl_stage_3_uses_a_pd_of_one():
    assert ecl(1_000_000, 0.02, 0.45, 120) == 450_000.0


PNL = [-10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10]


def test_var_at_an_exact_position():
    assert hist_var(PNL, 0.9) == 8.0


def test_var_interpolates_between_two_observations():
    assert hist_var(PNL, 0.95) == 9.0


def test_var_needs_data():
    with pytest.raises(ValueError):
        hist_var([], 0.99)
