from src.simulation import Simulation

def main() -> None:
    """
    Entry point for the Evolving Town simulation.
    Initializes the population and runs the process for 100 years.
    """
    initial_men = 100000
    initial_women = 100000
    years_to_simulate = 100

    sim = Simulation(initial_men, initial_women, years_to_simulate)
    sim.run()

if __name__ == "__main__":
    main()
