"""Bank performance ratios. Every ratio is a ratio of sums, never an average of ratios."""


def nim_pct(interest_income, interest_expense, avg_earning_assets):
    """Net interest margin, annualised from MONTHLY figures, in percent."""
    if avg_earning_assets <= 0:
        raise ValueError("earning assets must be positive")
    return round((interest_income - interest_expense) * 12 * 100 / avg_earning_assets, 2)


def cost_to_income_pct(operating_expense, net_interest_income, fee_income):
    """Operating expense as a percentage of net operating income."""
    income = net_interest_income + fee_income
    if income <= 0:
        raise ValueError("income must be positive")
    return round(operating_expense * 100 / income, 2)


def npa_pct(npa_amount, gross_advances):
    """Non-performing assets as a percentage of gross advances."""
    if gross_advances <= 0:
        raise ValueError("gross advances must be positive")
    return round(npa_amount * 100 / gross_advances, 2)
