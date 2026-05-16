import random
from typing import List
from src.person import Person,Sex
from src.logic.fertility_probs import get_pregnancy_probability, get_number_of_babies
from src.constants import ( 
    PREGNANCY_DURATION_MONTHS, 
    MALE_BIRTH_PROBABILITY, 
    MIN_REPRODUCTION_AGE
)
from src.utils.math_utils import annual_prob_to_monthly

class ReproductionManager:
    """
    Manages pregnancies and births within the population.
    """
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

    def _handle_pregnancy(self, mother: Person) -> tuple[int, List[Person]]:
        """Advances pregnancy duration and triggers birth after defined duration."""
        mother.months_pregnant += 1
        if mother.months_pregnant >= PREGNANCY_DURATION_MONTHS:
            return self._give_birth(mother)
        return 0, []

    def _give_birth(self, mother: Person) -> tuple[int, List[Person]]:
        """Handles the birth event, creating new babies and updating parents' stats."""
        num_babies = get_number_of_babies()
        mother.children_had += num_babies
        
        # Update father's children count if known
        father = mother.pregnancy_partner
        if father and father.is_alive:
            father.children_had += num_babies
        
        mother.is_pregnant = False
        mother.months_pregnant = 0
        mother.pregnancy_partner = None
        
        babies = []
        for _ in range(num_babies):
            baby_sex = Sex.MALE if random.random() < MALE_BIRTH_PROBABILITY else Sex.FEMALE
            babies.append(Person(baby_sex, 0))
            
        return num_babies, babies

    def _check_for_new_pregnancy(self, person: Person) -> None:
        """Determines if a woman becomes pregnant based on couple criteria and probability."""
        if person.partner and person.age_years >= MIN_REPRODUCTION_AGE:
            max_children_desired = min(person.desired_children, person.partner.desired_children)
            if person.children_had < max_children_desired:
                preg_prob_annual = get_pregnancy_probability(person.age_years)
                preg_prob_monthly = annual_prob_to_monthly(preg_prob_annual)
                if random.random() < preg_prob_monthly:
                    person.is_pregnant = True
                    person.months_pregnant = 0
                    person.pregnancy_partner = person.partner
