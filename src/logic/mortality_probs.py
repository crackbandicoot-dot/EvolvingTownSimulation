import random
from src.person import Sex
from src.utils.math_utils import interval_to_annual_prob

def get_death_probability(age_years: float, sex: Sex) -> float:
    """
    Returns the annual death probability based on age and sex.
    The table values are treated as interval probabilities over the age bracket's duration.

    Args:
        age_years: The age of the person in years.
        sex: The Sex of the person.

    Returns:
        The probability [0, 1] of dying within a year.
    """
    if 0 <= age_years < 12:
        # Bracket 0-12, duration 12 years, interval_prob 0.25
        return interval_to_annual_prob(0.25, 12)
    elif 12 <= age_years < 45:
        # Bracket 12-45, duration 33 years
        prob = 0.1 if sex == Sex.MALE else 0.15
        return interval_to_annual_prob(prob, 33)
    elif 45 <= age_years < 76:
        # Bracket 45-76, duration 31 years
        prob = 0.3 if sex == Sex.MALE else 0.35
        return interval_to_annual_prob(prob, 31)
    elif 76 <= age_years <= 125:
        # Bracket 76-125, duration 49 years
        prob = 0.7 if sex == Sex.MALE else 0.65
        return interval_to_annual_prob(prob, 49)
    return 1.0  # Over 125 years old

def get_solitude_period_months(age_years: float) -> float:
    """
    Returns the mean solitude period in months based on age.
    This value is intended to be used with an exponential distribution.

    Args:
        age_years: The age of the person in years.

    Returns:
        The mean solitude period in months.
    """
    if 12 <= age_years < 15:
        return 3
    elif 15 <= age_years < 21:
        return 6
    elif 21 <= age_years < 35:
        return 6
    elif 35 <= age_years < 45:
        return 12
    elif 45 <= age_years < 60:
        return 24
    elif 60 <= age_years <= 125:
        return 48
    return 0
