from src.constants import MONTHS_IN_YEAR

def annual_prob_to_monthly(prob_annual: float) -> float:
    """Converts an annual probability to an equivalent monthly probability."""
    return 1.0 - (1.0 - prob_annual) ** (1.0 / MONTHS_IN_YEAR)

def interval_to_annual_prob(interval_prob: float, years: float) -> float:
    """
    Calculates the annual probability p_annual such that the total probability
    over 'years' is 'interval_prob'.
    1 - (1 - p_annual)^years = interval_prob
    p_annual = 1 - (1 - interval_prob)^(1 / years)
    """
    if years <= 0:
        return 0.0
    return 1.0 - (1.0 - interval_prob) ** (1.0 / years)
