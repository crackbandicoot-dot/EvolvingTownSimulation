
# Evolving Town

It is desired to know the population evolution of a certain region. It is known that the probability of a person dying is uniformly distributed and corresponds, according to their age and sex, to the following table:

| Age | Man | Woman |
| :--- | :--- | :--- |
| 0-12 | 0.25 | 0.25 |
| 12-45 | 0.1 | 0.15 |
| 45-76 | 0.3 | 0.35 |
| 76-125 | 0.7 | 0.65 |

Similarly, it is known that the probability of a woman getting pregnant is uniform and is related to age:

| Age | Pregnancy Probability |
| :--- | :--- |
| 12-15 | 0.2 |
| 15-21 | 0.45 |
| 21-35 | 0.8 |
| 35-45 | 0.4 |
| 45-60 | 0.2 |
| 60-125 | 0.05 |

For a woman to get pregnant, she must have a partner and not have reached the maximum number of children she or her partner desired to have at that moment. The number of children each person desires to have is uniformly distributed according to the following table:

| Number | Probability |
| :--- | :--- |
| 1 | 0.6 |
| 2 | 0.75 |
| 3 | 0.35 |
| 4 | 0.2 |
| 5 | 0.1 |
| more than 5 | 0.05 |

For two people to be a couple, they must be single at that moment and must desire to have a partner. The desire to have a partner is related to age:

| Age | Probability of Wanting a Partner |
| :--- | :--- |
| 12-15 | 0.6 |
| 15-21 | 0.65 |
| 21-35 | 0.8 |
| 35-45 | 0.6 |
| 45-60 | 0.5 |
| 60-125 | 0.2 |

If two people of different sexes are single and both desire to have partners, then the probability of becoming a couple is related to the age difference:

| Age Difference | Probability of Establishing a Couple |
| :--- | :--- |
| 0-5 | 0.45 |
| 5-10 | 0.4 |
| 10-15 | 0.35 |
| 15-20 | 0.25 |
| 20 or more | 0.15 |

When two people are in a couple, the probability of a breakup occurring is uniformly distributed and is 0.2. When a person separates, or becomes widowed, they need to be alone for a period of time that is exponentially distributed with a parameter that is related to age:

| Age | Solitude Period |
| :--- | :--- |
| 12-15 | 3 months |
| 15-21 | 6 months |
| 21-35 | 6 months |
| 35-45 | 1 year |
| 45-60 | 2 years |
| 60-125 | 4 years |

When all conditions are met and a woman gets pregnant, she may or may not have a multiple pregnancy, and this is uniformly distributed according to the following probabilities:

| Number of Babies | Probability |
| :--- | :--- |
| 1 | 0.7  |
| 2 | 0.18 |
| 3 | 0.08 |
| 4 | 0.04 |
| 5 | 0.02 |

The probability of the sex of each born baby is uniform 0.5.

Assuming an initial population of M women and H men and that each inhabitant, at the initial moment, has an age that is uniformly distributed (U(0,100)), carry out a simulation process to determine how the population evolves over a period of 100 years.