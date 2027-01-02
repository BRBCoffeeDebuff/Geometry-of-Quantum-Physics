# 65A · What does it cost to identify the visit to the same dial position?

31 December 2026 UTC · [Source 19af9971](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/19af9971bf8eceb7b5e85d4d9d49227e5a58ac43) · [Plan](../RESEARCH_PLAN.md)

## Target and prior work

Use [64Z](lastdate.md) with $n+1$ orthogonal dates, two overlapping windows, one date modulo $n$, arbitrary phase, and an extra reported bit guessing whether the endpoint was 0 or $n$. Require the same measurement on every input. Minimize the sum $D$ of window shortfalls at each endpoint success probability. First combine (1) with two-path distinguishability. Test if it is tight. Seek a sharp bound for perfect identification, then all intermediate values by optimizing weighted sums. No promise of time covariance or actual energy calibration. Compare with an ordinary delayed pulse clock where time distributions shift.

* [Bagan et al., Eqs. (1)–(3)](https://arxiv.org/pdf/1509.04592#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.116.160406), and the [64Y references](datepairs-protocol.md) give the two-path and multipath tradeoffs. [Carmeli, Heinosaari and Toigo, Theorem 2](https://arxiv.org/pdf/1804.09693#page=7), [PRA](https://doi.org/10.1103/PhysRevA.98.012126), reduce a post-measurement information task to state discrimination. Use joint measurement optimization, positive matrix duality and symmetry as prior techniques. The labels here serve two overlapping windows and the bit concerns a pair excluded from both windows.
* Searches included quantum clocks, ambiguity of the cycle, duality games, multi-observable discrimination and recent work. Only accessible versions and indexed results. No claim of priority. A device with an input flag is an established failure control.

## Before computation

Four steps per cycle and the preparation of [64Z](lastdate-protocol.md). For the registered score use $W=.5(2P_{\rm cycle}-1)-4D$ where $P_{\rm cycle}$ is the average correct binary guess for the equiprobable endpoint inputs. Test the analytic optimum by constructing a measurement, propagating inputs and checking all dual eigenvalue constraints to $10^{-8}$. Hold out other sizes and weight choices. Include a perfect cycle counter, a blind bit, and a receiver given the family flag. Estimate both original date and phase scores and the binary score with 200,000 independent triggers per family, seed 65001. Reject for excess above .22 allowing .04 aggregate systematic error. Retain every trial. Check the elementary bound against the sharp one before making recommendations.

## Search log

~~~text
site:arxiv.org duality relations three measurements predictability and visibility two path information distinguishability success optimal trade off multiple path detector quantum eraser
site:arxiv.org quantum clock unwrapping which cycle absolute time phase periodic clock information uncertainty cycle count complementarity phase slips
site:arxiv.org simultaneous discrimination three orthogonal states subsets overlapping sets side information optimal POVM quantum guessing postmeasurement information semidefinite dual
site:arxiv.org interference joint guessing games multiple marginals incompatibility witnesses robustness duality approximate joint measurements several mutually unbiased observables Fourier multipath
site:arxiv.org "duality" distinguishability multipath coherence predictability which path "Bagan" 2025 2026 equality
site:arxiv.org sharp trade-off quantum visibility distinguishability path guessing three parties complementary state discrimination unknown ensemble postmeasurement information exact trade-off
site:arxiv.org "State discrimination with post-measurement information" Theorem Carmeli Heinosaari Toigo upper bound optimal POVM
site:arxiv.org "optimal discrimination" posterior classical partial information quantum measurements semidefinite program Helstrom Ha Kim 2025 2026
site:arxiv.org relative entropy visibility distinguishability two path overlap squared Englert quantum eraser tight unambiguous records
site:arxiv.org "time-frequency" "ambiguity" clocks quantum estimation different time bins satellite precise delay absolute measurement distinguishability phase cycle ambiguity 2026
site:arxiv.org "global" "time" quantum clocks resolving ambiguity Ramsey fringe phase estimation counting measurement periodic uncertainty clock absolute time 2025 2026
~~~
