import random

def get_pregnancy_probability(age_years: float) -> float:
    """
    Returns the annual pregnancy probability for a woman based on age.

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
    Returns the number of desired children based on the given probabilities.
    The probabilities are normalized to sum to 1.

    Returns:
        An integer representing the number of children desired.
    """
    probs = [0.6, 0.75, 0.35, 0.2, 0.1, 0.05]
    total = sum(probs)
    normalized_probs = [p / total for p in probs]
    
    rand = random.random()
    cumulative = 0.0
    for i, p in enumerate(normalized_probs, start=1):
        cumulative += p
        if rand <= cumulative:
            return i if i <= 5 else 6
    return 1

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
