import random
from src.constants import Sex

def get_death_probability(age_years: float, sex: Sex) -> float:
    """
    Returns the annual death probability based on age and sex.

    Args:
        age_years: The age of the person in years.
        sex: The Sex of the person.

    Returns:
        The probability [0, 1] of dying within a year.
    """
    if 0 <= age_years < 12:
        return 0.25
    elif 12 <= age_years < 45:
        return 0.1 if sex == Sex.MALE else 0.15
    elif 45 <= age_years < 76:
        return 0.3 if sex == Sex.MALE else 0.35
    elif 76 <= age_years <= 125:
        return 0.7 if sex == Sex.MALE else 0.65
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
