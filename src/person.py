import random
from typing import Optional
from src.logic.fertility_probs import get_desired_children
from enum import Enum

class Sex(Enum):
    """
    Enum representing the sex of an inhabitant.
    """
    MALE = "Man"
    FEMALE = "Woman"

class Person:
    """
    Represents an inhabitant of the town region.

    Attributes:
        sex: The Sex of the person (MALE or FEMALE).
        age_months: The current age of the person in months.
        is_alive: Boolean flag indicating if the person is alive.
        partner: Reference to another Person object if in a couple, else None.
        solitude_until_month: The month index until which the person stays alone.
        children_had: Total number of children this person has had.
        desired_children: The total number of children this person wants to have.
        is_pregnant: Boolean flag for women indicating pregnancy.
        months_pregnant: Counter for the duration of the pregnancy.
        pregnancy_partner: Reference to the partner responsible for the pregnancy, if applicable.
    """
    def __init__(self, sex: Sex, age_months: int) -> None:
        self.sex = sex
        self.age_months = age_months
        self.is_alive = True
        self.partner: Optional['Person'] = None
        self.solitude_until_month: int = 0
        self.children_had: int = 0
        self.desired_children = get_desired_children()
        self.is_pregnant = False
        self.months_pregnant = 0
        self.pregnancy_partner: Optional['Person'] = None
        
    @property
    def age_years(self) -> float:
        """Returns the age of the person in years."""
        return self.age_months / 12.0

    def is_single(self) -> bool:
        """Returns True if the person has no partner."""
        return self.partner is None

    def can_partner(self, current_month: int) -> bool:
        """Checks if the person is eligible to form a new couple."""
        return self.is_single() and current_month >= self.solitude_until_month and self.age_years >= 12

    def set_partner(self, partner: 'Person') -> None:
        """Links this person and another as partners."""
        self.partner = partner
        partner.partner = self

    def break_up(self) -> None:
        """Dissolves the partnership with the current partner."""
        if self.partner:
            self.partner.partner = None
        self.partner = None
