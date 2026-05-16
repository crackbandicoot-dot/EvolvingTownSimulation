import random
from typing import List
from src.person import Person
from src.constants import Sex
from src.logic.fertility_probs import get_pregnancy_probability, get_number_of_babies

class ReproductionManager:
    """
    Manages pregnancies and births within the population.
    """
    def __init__(self) -> None:
        # No initialization required for this manager
        pass

    def _annual_prob_to_monthly(self, prob_annual: float) -> float:
        """Converts an annual probability to an equivalent monthly probability."""
        return 1.0 - (1.0 - prob_annual) ** (1.0 / 12.0) if prob_annual < 1.0 else 1.0

    def process_reproduction(self, alive_population: List[Person]) -> tuple[int, List[Person]]:
        """
        Processes established pregnancies and checks for new ones.
        Returns the number of births and a list of new Person objects.
        """
        new_babies = []
        births_count = 0

        for person in alive_population:
            if person.sex == Sex.FEMALE:
                if person.is_pregnant:
                    count, babies = self._handle_pregnancy(person)
                    births_count += count
                    new_babies.extend(babies)
                else:
                    self._check_for_new_pregnancy(person)

        return births_count, new_babies

    def _handle_pregnancy(self, person: Person) -> tuple[int, List[Person]]:
        """Advances pregnancy duration and triggers birth after 9 months."""
        person.months_pregnant += 1
        if person.months_pregnant >= 9:
            return self._give_birth(person)
        return 0, []

    def _give_birth(self, person: Person) -> tuple[int, List[Person]]:
        """Handles the birth event, creating new babies and updating parents' stats."""
        num_babies = get_number_of_babies()
        person.children_had += num_babies
        
        # Update father's children count if known
        father = person.pregnancy_partner
        if father and father.is_alive:
            father.children_had += num_babies
        
        person.is_pregnant = False
        person.months_pregnant = 0
        person.pregnancy_partner = None
        
        babies = []
        for _ in range(num_babies):
            baby_sex = Sex.MALE if random.random() < 0.5 else Sex.FEMALE
            babies.append(Person(baby_sex, 0))
            
        return num_babies, babies

    def _check_for_new_pregnancy(self, person: Person) -> None:
        """Determines if a woman becomes pregnant based on couple criteria and probability."""
        if person.partner and person.age_years >= 12:
            max_children_desired = min(person.desired_children, person.partner.desired_children)
            if person.children_had < max_children_desired:
                preg_prob_annual = get_pregnancy_probability(person.age_years)
                preg_prob_monthly = self._annual_prob_to_monthly(preg_prob_annual)
                if random.random() < preg_prob_monthly:
                    person.is_pregnant = True
                    person.months_pregnant = 0
                    person.pregnancy_partner = person.partner
