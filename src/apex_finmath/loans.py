"""Loan arithmetic."""


def emi(principal, annual_rate_pct, months):
    """Equated monthly instalment: P * r * (1 + r)^n / ((1 + r)^n - 1).

    ``annual_rate_pct`` is a percentage (8.0 means 8% a year); r is the monthly rate.
    """
    if principal <= 0 or months <= 0:
        raise ValueError("principal and months must be positive")
    r = annual_rate_pct / 1200
    if r == 0:
        return round(principal / months, 2)
    growth = (1 + r) ** months
    return round(principal * r * growth / (growth - 1), 2)
