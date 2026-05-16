import random
from typing import List
from src.person import Person
from src.constants import Sex
from src.logic.social_probs import get_partner_desire_probability, get_couple_establishment_probability
from src.logic.mortality_probs import get_solitude_period_months

class RelationshipManager:
    """
    Manages the formation and dissolution of couples.
    """
    def __init__(self) -> None:
        # No initialization required for this manager
        pass

    def _annual_prob_to_monthly(self, prob_annual: float) -> float:
        """Converts an annual probability to an equivalent monthly probability."""
        return 1.0 - (1.0 - prob_annual) ** (1.0 / 12.0) if prob_annual < 1.0 else 1.0

    def process_breakups(self, alive_population: List[Person], current_month: int) -> None:
        """Determines if existing couples break up based on probability."""
        couples_checked = set()
        breakup_prob_monthly = self._annual_prob_to_monthly(0.2)

        for person in alive_population:
            if person.partner and person not in couples_checked:
                if random.random() < breakup_prob_monthly:
                    self._perform_breakup(person, current_month)
                else:
                    couples_checked.add(person)
                    couples_checked.add(person.partner)

    def _perform_breakup(self, person: Person, current_month: int) -> None:
        """Executes a breakup and sets solitude periods for both partners."""
        p1 = person
        p2 = person.partner
        if not p2:
            return

        for p in (p1, p2):
            mean_solitude = get_solitude_period_months(p.age_years)
            solitude_months = int(random.expovariate(1.0 / mean_solitude)) if mean_solitude > 0 else 0
            p.solitude_until_month = current_month + solitude_months
        
        p1.break_up()

    def process_new_couples(self, alive_population: List[Person], current_month: int) -> None:
        """Identifies singles wanting a partner and attempts to match them."""
        singles_looking_men, singles_looking_women = self._get_singles_looking_for_partner(
            alive_population, current_month
        )
        
        random.shuffle(singles_looking_men)
        random.shuffle(singles_looking_women)
        
        self._match_couples(singles_looking_men, singles_looking_women)

    def _get_singles_looking_for_partner(
        self, alive_population: List[Person], current_month: int
    ) -> tuple[List[Person], List[Person]]:
        """Filters the population for people eligible and willing to find a partner."""
        men = []
        women = []
        for person in alive_population:
            if person.can_partner(current_month) and \
               random.random() < get_partner_desire_probability(person.age_years):
                if person.sex == Sex.MALE:
                    men.append(person)
                else:
                    women.append(person)
        return men, women

    def _match_couples(self, men: List[Person], women: List[Person]) -> None:
        """Matches men and women into couples based on age difference probability."""
        for man in men:
            if not women:
                break
            
            woman = women[0]
            age_diff = abs(man.age_years - woman.age_years)
            prob_couple = get_couple_establishment_probability(age_diff)
            
            if random.random() < prob_couple:
                man.set_partner(woman)
                women.pop(0)
