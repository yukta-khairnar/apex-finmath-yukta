"""Credit and market risk."""
import math


def stage(days_past_due):
    """IFRS 9 stage: 3 if more than 90 days past due, 2 if more than 30, otherwise 1."""
    if days_past_due > 90:
        return 3
    if days_past_due > 30:
        return 2
    return 1


def ecl(exposure, pd, lgd, days_past_due):
    """Expected credit loss = exposure x effective PD x LGD (stage 3: PD 1; stage 2: three times PD, at most 1)."""
    s = stage(days_past_due)
    effective = 1.0 if s == 3 else min(1.0, pd * 3) if s == 2 else pd
    return round(exposure * effective * lgd, 2)


def hist_var(pnl, confidence):
    """Historical-simulation VaR: minus the (1 - confidence) quantile of daily P&L, linear interpolation."""
    if not pnl:
        raise ValueError("need at least one P&L value")
    values = sorted(pnl)
    position = (1 - confidence) * (len(values) - 1)
    low = math.floor(position)
    high = min(low + 1, len(values) - 1)
    quantile = values[low] + (position - low) * (values[high] - values[low])
    return round(-quantile, 2)
