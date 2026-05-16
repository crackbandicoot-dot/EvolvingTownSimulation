import random

def get_partner_desire_probability(age_years: float) -> float:
    """
    Returns the probability of a person wanting a partner based on age.

    Args:
        age_years: The age of the person in years.

    Returns:
        The probability [0, 1] of wanting a partner.
    """
    if 12 <= age_years < 15:
        return 0.6
    elif 15 <= age_years < 21:
        return 0.65
    elif 21 <= age_years < 35:
        return 0.8
    elif 35 <= age_years < 45:
        return 0.6
    elif 45 <= age_years < 60:
        return 0.5
    elif 60 <= age_years <= 125:
        return 0.2
    return 0.0

def get_couple_establishment_probability(age_diff_years: float) -> float:
    """
    Returns the probability of a couple establishing based on age difference.

    Args:
        age_diff_years: The absolute difference in years between two people.

    Returns:
        The probability [0, 1] of establishing a couple.
    """
    if 0 <= age_diff_years < 5:
        return 0.45
    elif 5 <= age_diff_years < 10:
        return 0.4
    elif 10 <= age_diff_years < 15:
        return 0.35
    elif 15 <= age_diff_years < 20:
        return 0.25
    else:
        return 0.15
