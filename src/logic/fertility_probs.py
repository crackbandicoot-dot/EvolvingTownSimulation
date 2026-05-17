import random
from src.utils.math_utils import interval_to_annual_prob

def get_pregnancy_probability(age_years: float) -> float:
    """
    Returns the annual pregnancy probability for a woman based on age.
    The table values are treated as interval probabilities over the age bracket's duration.

    Args:
        age_years: The age of the woman in years.

    Returns:
        The annual probability [0, 1] of getting pregnant.
    """
    if 12 <= age_years < 15:
        return 0.2
    elif 15 <= age_years < 21:
        return 0.45
    elif 21 <= age_years < 35:
        return 0.8
    elif 35 <= age_years < 45:
        return 0.4
    elif 45 <= age_years < 60:
        return 0.2
    elif 60 <= age_years <= 125:
        return 0.05
    return 0.0

def get_desired_children() -> int:
    """
    Returns the number of desired children.
    Each probability in the table is treated as a sequential hurdle:
    - 60% chance to want at least 1 child.
    - If they want the i-th child, there is a P_i chance they will want the (i+1)-th.

    Returns:
        An integer representing the number of children desired.
    """
    # Probabilities for 1, 2, 3, 4, 5, >5
    # Interpreted as: 60% chance to want 1st, 75% chance to want 2nd (if they want 1st), etc.
    hurdles = [0.6, 0.75, 0.35, 0.2, 0.1, 0.05]
    
    count = 0
    for prob in hurdles:
        if random.random() <= prob:
            count += 1
        else:
            break
            
    # if they pass all hurdles, they want 6 (representing "more than 5")
    return count

def get_number_of_babies() -> int:
    """
    Returns the number of babies in a pregnancy based on multiple pregnancy probabilities.
    The probabilities are normalized to sum to 1.

    Returns:
        The number of babies (1-5).
    """
    probs = [0.7, 0.18, 0.08, 0.04, 0.02]
    total = sum(probs)
    normalized_probs = [p / total for p in probs]
    
    rand = random.random()
    cumulative = 0.0
    for i, p in enumerate(normalized_probs, start=1):
        cumulative += p
        if rand <= cumulative:
            return i
    return 1
