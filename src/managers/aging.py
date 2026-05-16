import random
from typing import List, Tuple
from src.person import Person
from src.logic.mortality_probs import get_death_probability, get_solitude_period_months

class AgingManager:
    """
    Manages the aging and mortality of the population.
    """
    def __init__(self) -> None:
        # No initialization required for this manager
        pass

    def _annual_prob_to_monthly(self, prob_annual: float) -> float:
        """Converts an annual probability to an equivalent monthly probability."""
        return 1.0 - (1.0 - prob_annual) ** (1.0 / 12.0) if prob_annual < 1.0 else 1.0

    def process_aging_and_death(self, alive_population: List[Person], current_month: int) -> int:
        """
        Increments age for every person and determines if they die.
        Handles widowing if a partner dies.
        """
        deaths = 0
        for person in alive_population:
            person.age_months += 1
            death_prob_annual = get_death_probability(person.age_years, person.sex)
            death_prob_monthly = self._annual_prob_to_monthly(death_prob_annual)
            
            if random.random() < death_prob_monthly or person.age_years >= 125:
                person.is_alive = False
                deaths += 1
                self._handle_widowing(person, current_month)
        return deaths

    def _handle_widowing(self, person: Person, current_month: int) -> None:
        """Sets the solitude period for the surviving partner."""
        if person.partner:
            surviving_partner = person.partner
            mean_solitude = get_solitude_period_months(surviving_partner.age_years)
            solitude_months = int(random.expovariate(1.0 / mean_solitude)) if mean_solitude > 0 else 0
            surviving_partner.solitude_until_month = current_month + solitude_months
            surviving_partner.break_up()
