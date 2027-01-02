# 76G · Can a single launch log expose a wrong action despite a hidden store?

1 January 2027 UTC · [Source aff0378f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aff0378f613b477b8ac46b18eb63db741b65d9ed) · [Plan](../RESEARCH_PLAN.md)

## Smallest difference and search

Keep one randomly interleaved train, a log of the calibrated sharp frequency used on each pulse and meter totals at block boundaries. No change of mixture. Assume a fixed bound on the entire unmeasured energy range, no disposal, reset or external work and simultaneous errors bounded on cumulative readings. Test whether **any positive slope** can reconcile all recorded intervals. Challenge [76F's matching histograms](bandspread.md) and a hidden sequence with memory. Seek a short failure certificate and distinguish accounting feasibility from a physical mechanism.

* [67D](paidpairs.md) already tests every contiguous interval, allowing disposal and fixed inputs. [76D](borrowed.md) controls the spread from borrowing. [76E](trainlaw.md) uses total variation in incoming energy with no source log. [76F](bandspread.md) changes preparation probabilities. The review there covers inference from aggregate labels. Here the slope and the starting balance are unknown, and neither boundary may be crossed.
* [Lauricella and Fagiano, feasible parameter sets, Eq. (22)](https://arxiv.org/pdf/2001.07628#page=5), [IEEE TAC](https://doi.org/10.1109/TAC.2020.2970146), describe the intersection of bounded-error constraints. [Finite battery scheduling](https://arxiv.org/pdf/1401.2376#page=5), [IEEE JSAC](https://doi.org/10.1109/JSAC.2015.2391571), treats cumulative energy feasibility with known harvesting, including wastage. [Learning from Aggregate Responses, §2](https://arxiv.org/abs/2401.11081), preprint, considers losses on grouped responses. A scalar feasible interval and cumulative capacity are established ideas. The issue is what the clock log can reject in this specific experiment.
* Public articles and indexed excerpts. Queries included system identification, storage sizing, network calculus, calibration, aggregate learning, quantum energy accounting and subsequent work. No exhaustive coverage or priority claim.

## Controls fixed before calculation

Calibrated angular frequencies 1 and 2 with equal independent probabilities. Input energies under the null are proportional with an unknown common factor. Auxiliary width 1 in the same independent energy units. Read the cumulative energy every 8 pulses in a 128-pulse train. Allow absolute .025 error at each boundary, including the starting one. A single primary comparison rejects if no constant positive factor fits all intervals after these bounds. Require a simultaneous calibration failure probability below .001 for the train. Simulate 20,000 trains per control with seed 76007. Test exact, rescaled, delayed, permuted, independent energy with matching histograms, weak jitter, hidden state driven by the last label, leaked energy and deliberately broken preparation logs. Test several widths, block sizes and lengths as exploratory designs. Use independent linear programming and exhaustive small cases at $10^{-8}$ tolerance. A false rejection within the declared deterministic allowances breaks the criterion. Compare a quantum energy-conserving delay with a classical balance. Keep all failures and distinguish trains from repeated observations within a train.

## Search log

~~~text
single train random pulse energy logged frequencies aggregate measurements unknown gain verification action spread calibration bounded error set membership interval linear regression
site:arxiv.org aggregate labels regression random bags individual mean squared error bounds aggregate regression responses
set membership identification bounded error single parameter linear model unknown slope interval strip data intersection bounded errors identification
site:arxiv.org estimation aggregate level data error rates grouped samples linear regression instance mean square loss 2025 2026
site:arxiv.org test equality of sum quantum conserved quantities stochastic energy assigned transition counting statistics energy sum frequency photons calibration
site:arxiv.org regression aggregate measures identical composition swapping individual labels group regression consistency learning labels sum permutation
mechanical determination of Planck constant calorimetry photon numbers broadband energy current single photons calibrated standards
site:arxiv.org "set-membership" bounded noise intersection feasible parameter set linear regression halfspaces measurement error strip
site:arxiv.org "feasible parameter set" set membership identification linear regression bounded error disturbances regression strips intersection
site:arxiv.org "Learning from Aggregate responses" "bag" loss expected instance linear responses
site:arxiv.org "learning from label proportions" squared loss individual risk group level sum regression unbiased estimator loss proportion random
site:arxiv.org small ball probability Rademacher sums fourth moment Paley Zygmund lower bound Littlewood Offord concentration
"energy" "interval" cumulative energy arrivals battery constraints sufficient feasibility packet finite battery energy harvesting overflow offline scheduling
network calculus bounded buffer cumulative sums buffer occupancy maximum difference necessary sufficient lossless finite capacity storage sizing cumulative curve mass diagram rippl
site:arxiv.org finite battery energy harvesting constraints cumulative consumption necessary sufficient offline tunnel
storage sizing sequence residual minimum storage range cumulative sum both positive negative unknown gain minimize range minimax
site:arxiv.org storage required range cumulative imbalance integrated fluctuations renewable storage sizing mismatch energy storage capacity
~~~
