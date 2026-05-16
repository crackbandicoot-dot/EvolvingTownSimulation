from src.constants import MONTHS_IN_YEAR

def annual_prob_to_monthly(prob_annual: float) -> float:
    """Converts an annual probability to an equivalent monthly probability."""
    return 1.0 - (1.0 - prob_annual) ** (1.0 / MONTHS_IN_YEAR) if prob_annual < 1.0 else 1.0
