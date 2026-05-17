# Evolving Town: A Demographic Simulation Report

## Abstract

This report details a demographic simulation for a region referred to as "Evolving Town". The simulation aims to predict the population evolution over a period of 100 years using a stochastic Monte Carlo approach. The agent-based model tracks individual inhabitants (agents) subject to probabilistic events that determine their mortality, relationship formation, and reproduction over time. This document describes the theoretical model, its programming implementation with an emphasis on random variable simulation, and the results obtained over a century of simulated time.

## 1. The Model of the Simulation

The simulation operates on a monthly time step and uses an agent-based framework where each individual has properties such as sex, age, life status (alive/deceased), relationship status (single/partnered), and a defined period of solitude following a breakup or widowhood. The demographic dynamics rely on four core modules:

1.  **Mortality:** The probability of a person dying is dependent on their age and sex. These tables are treated as interval probabilities and converted to monthly evaluation metrics. 
2.  **Relationships:** People must be single and have a desire to form a partnership (dependent on age) to couple up. Once matched, the age difference yields the establishment probability. Couples have an annual uniform probability of separating (0.2). After a breakup or partner's death, people enter a refractory "solitude" period, its duration defined by an exponential distribution based on their age.
3.  **Fertility & Reproduction:** A female individual might get pregnant depending on uniform probabilities segmented by age brackets. A pregnancy only triggers if the woman is in a coupling and the desired children limit (for both partners) is not yet met. The number of babies resulting from a pregnancy is distributed through specific multiple-birth probabilities. 
4.  **Simulation Execution:** The initial population consists of men and women with ages uniformly distributed between 0 and 100. Over 1200 steps (100 years * 12 months), the engine systematically computes aging and death, processes relationship breakups, forms new couples, and calculates new births.

## 2. Simulation of Random Variables

The stochasticity of the system is derived from pseudo-random number generation in Python's `random` module. The implementation extensively uses techniques such as standard uniform continuous distribution sampling, interval scaling, sequential hurdle testing, and inverse transform sampling. 

### 2.1 Uniform Distribution (Ages and Simple Probability)

The initialization of the population uses a continuous uniform distribution to assign an initial age in months ranging up to 100 years.

```python
# snippet from src/simulation.py
for _ in range(men_count):
    age_months = int(random.uniform(0, 100) * 12)
    self.population.append(Person(Sex.MALE, age_months))
```

Most continuous probability evaluations (like checking if someone dies or gets pregnant in a time step) are handled by drawing a uniform random variate $\sim U(0,1)$ and comparing it to the calculated probability threshold for the iteration:

```python
# snippet from src/managers/aging.py
if random.random() < death_prob_monthly or person.age_years >= MAX_AGE_YEARS:
    person.is_alive = False
    deaths += 1
```

### 2.2 Exponential Distribution (Solitude Periods)

When a person becomes a widow or undergoes a split, their required solitary period is modeled via an exponential distribution. The `random.expovariate(lambda)` function gets utilized, where $\lambda = 1 / mean$:

```python
# snippet from src/managers/relationships.py
mean_solitude = get_solitude_period_months(surviving_partner.age_years)
solitude_months = int(random.expovariate(1.0 / mean_solitude)) if mean_solitude > 0 else 0
surviving_partner.solitude_until_month = current_month + solitude_months
```

### 2.3 Cumulative Probabilities & Discrete Inverse Transform Methods

For discrete variables with explicit non-uniform distributions defined by frequency tables (like the *number of babies per birth*), an inverse transform sampling logic computes cumulative normalized probabilities. A uniformly generated random variable is sequentially compared with the cumulative distribution function (CDF):

```python
# snippet from src/logic/fertility_probs.py
def get_number_of_babies() -> int:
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
```

### 2.4 Sequential Hurdle Model (Desired Children)

Computing the number of desired children uses sequential stochastic checks simulating hurdles. The person must consistently satisfy uniform conditional probabilities to desire the $n$-th child:

```python
# snippet from src/logic/fertility_probs.py
def get_desired_children() -> int:
    hurdles = [0.6, 0.75, 0.35, 0.2, 0.1, 0.05]
    count = 0
    for prob in hurdles:
        if random.random() <= prob:
            count += 1
        else:
            break
    return count
```

## 3. Results of the Simulation

The simulation was configured to run on a base parameter of an extremely dense initial population ($200,000$ inhabitants) across $100$ years to observe long-term secular trends without statistical noise affecting small-sample bottlenecks.

| Time     | Population | Cumulative Births | Cumulative Deaths | 
| :------- | :--------: | :---------------: | :---------------: | 
| Initial  |  200,000   |        0          |         0         | 
| Year 10  |  211,366   |     41,764        |      30,398       | 
| Year 20  |  203,914   |     64,673        |      60,759       | 
| Year 30  |  191,809   |     85,691        |      93,882       |
| Year 40  |  173,643   |    101,374        |     127,731       |
| Year 50  |  156,812   |    113,645        |     156,833       | 
| Year 60  |  139,685   |    123,233        |     183,548       |
| Year 70  |  123,677   |    130,736        |     207,059       | 
| Year 80  |  107,853   |    136,474        |     228,621       | 
| Year 90  |   92,375   |    140,749        |     248,374       | 
| Year 100 |   77,986   |    143,890        |     265,904       | 

### Conclusion
As observed in the final statistics of the century simulation, under the exact probabilities configured for Evolving Town—notably combining restrictive mating criteria with high probability hurdles in multi-child aspirations leading to lowering replacement birthrates—the population exhibits a **negative growth rate (decline)** overall. Specifically, after a brief apex in the earliest decade (culminating in over $211,000$ inhabitants due to immediate births overcoming the unadjusted age profile deaths), the trend reverses sharply. By year 100, births have effectively plateaued, culminating in merely a $\sim78,000$ final active population size. Total recorded deaths ($265,904$) heavily overshadows the overall gross birth yield ($143,890$), indicating an aging demographic that fails to stabilize at replacement levels.