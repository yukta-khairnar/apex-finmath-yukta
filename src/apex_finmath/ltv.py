"""Loan-to-value."""
import math


def loan_to_value_pct(loan_amount, property_value):
    """Loan-to-value ratio as a PERCENTAGE of the property value."""
    if property_value <= 0:
        raise ValueError("property value must be positive")
    return round(loan_amount / property_value, 2)
