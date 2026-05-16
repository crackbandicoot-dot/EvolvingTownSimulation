import random
from typing import List
from src.person import Person
from src.constants import Sex
from src.managers.aging import AgingManager
from src.managers.relationships import RelationshipManager
from src.managers.reproduction import ReproductionManager

class Simulation:
    """
    Orchestrates the population evolution simulation over time.
    """
    def __init__(self, initial_men: int, initial_women: int, years: int) -> None:
        self.months_to_simulate = years * 12
        self.current_month = 0
        self.population: List[Person] = []
        
        self.births = 0
        self.deaths = 0
        
        self.aging_manager = AgingManager()
        self.relationship_manager = RelationshipManager()
        self.reproduction_manager = ReproductionManager()

        self._initialize_population(initial_men, initial_women)

    def _initialize_population(self, men_count: int, women_count: int) -> None:
        """Creates the initial population with uniformly distributed ages."""
        for _ in range(men_count):
            age_months = int(random.uniform(0, 100) * 12)
            self.population.append(Person(Sex.MALE, age_months))
            
        for _ in range(women_count):
            age_months = int(random.uniform(0, 100) * 12)
            self.population.append(Person(Sex.FEMALE, age_months))

    def step(self) -> None:
        """Executes a single month's worth of simulation logic."""
        alive_population = [p for p in self.population if p.is_alive]
        
        # 1. Aging and Death
        new_deaths = self.aging_manager.process_aging_and_death(alive_population, self.current_month)
        self.deaths += new_deaths
        
        alive_population = [p for p in self.population if p.is_alive]

        # 2. Couples Break up
        self.relationship_manager.process_breakups(alive_population, self.current_month)

        # 3. Forming Couples
        self.relationship_manager.process_new_couples(alive_population, self.current_month)

        # 4. Pregnancies and births
        new_births, new_babies = self.reproduction_manager.process_reproduction(alive_population)
        self.births += new_births
        self.population.extend(new_babies)

        self.current_month += 1

    def run(self) -> None:
        """Runs the simulation for the specified duration and prints periodic summaries."""
        print(f"Starting simulation for {self.months_to_simulate // 12} years.")
        print(f"Initial population: {len(self.population)}")
        
        for month in range(self.months_to_simulate):
            self.step()
            if (month + 1) % 120 == 0:  # Every 10 years
                alive = sum(1 for p in self.population if p.is_alive)
                print(f"Year {(month + 1) // 12}: Population = {alive} (Births: {self.births}, Deaths: {self.deaths})")

        final_alive = sum(1 for p in self.population if p.is_alive)
        print("Simulation complete.")
        print(f"Final population: {final_alive}")
        print(f"Total births: {self.births}")
        print(f"Total deaths: {self.deaths}")
