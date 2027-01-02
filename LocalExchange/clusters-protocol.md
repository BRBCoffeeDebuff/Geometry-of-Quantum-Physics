# 63Z · Does a delay that preserves the whole count distribution force single events?

31 December 2026 UTC · [Source 391e9624](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/391e962495414f67cb037f8469e8cfeba8904ff3) · [Plan](../RESEARCH_PLAN.md)

## Question and prior screen

Use [63V's one fixed delay, collinear boosts and time shifts](onepath.md) on fixed-polarization free pulses. Suppose a nonnegative finite integer count on each input has the same law as the sum on the two outputs, with the laws of independent copies of the same meter. Impose stability of the count law only for weak fields, locally in each compact frequency band away from zero. No photon state space, quantum instrument, energy assignment or mean is supplied. Determine the full class and a falsifiable test for a single reported unit.

* [37K](../OpticalStates/split-proof.md) treats a calibrated quantum meter with one mode, a balanced splitter and a blank. Sharp measurement adds a strong constraint. [37N §1](../OpticalStates/symbol-proof.md) already uses splitting and known silence to find a jump distribution on each chain of strengths. Here neither the silence curve nor a common radial variable is supplied. The single delay acts differently on every frequency.
* [Feller's characterization as stated by Zhang, Li and Kerns, §2, Eqs. 2–3](https://arxiv.org/pdf/1701.03892#page=3), [published](https://doi.org/10.1556/012.2017.54.4.1377), gives the compound Poisson class once infinite divisibility on nonnegative integers holds. [Nehring, Theorem 1](https://doi.org/10.1214/ECP.v19-3622), Electronic Communications in Probability (2014), assumes independent Bernoulli thinning of **each point** and finite first moment. Splitting a wave is a different premise. Check exactly where point thinning would enter.
* [Vinogradov, §2.2](https://arxiv.org/pdf/1109.2014#page=5), [NIM A](https://doi.org/10.1016/j.nima.2011.11.086), and [Liu, Liu and Xu, pp. 2–4](https://arxiv.org/pdf/2605.27340#page=2), 2026 preprint, describe multiplication of detector records through crosstalk. These are realistic reasons to separate multiplicity from actual energy deposits. Searches of public sources and later citations do not establish priority.

## Fixed comparison

Use normalized action $A$ as the horizontal variable for reporting, with a baseline rate of one group per unit of action. Compare a single report per group with two reports in 30% of groups. Also match **mean** count by reducing group rate and try a saturated counter that reports at most one per arm. Use the two log rectangles of [63V](onepath.md), delay one, and hold out a chirped ramp and delay 0.4. Compare $A=1$ and $0.2,2,4$. Propagate fields and convolve independent arm laws. Check counts zero through 20 with an independent recurrence to $10^{-9}$ and spectral meshes to $10^{-7}$. Keep the tail. Include a finite sample run with fixed seed 63026.

Primary score at $A=1$ uses zero and exactly one, before and after recombination of the counts by addition. For each fully specified row use 20,000 independent launches per setting, systematic error at most 0.005 absolute per probability and rejection on any discrepancy above 0.03. Compare ordinary coherent quantum counting to classical stochastic receiver models. No inference from a simulation to the indivisibility of a quantum.

## Search log

~~~text
site:arxiv.org compound Poisson characterization discrete infinitely divisible Poisson splitting thinning independence photon count beam splitter Poisson processes
site:arxiv.org classical photon counting compound Poisson distribution clusters laser avalanche crosstalk generalized Poisson compound bursts
site:arxiv.org probability generating function discrete infinite divisibility Feller theorem compound Poisson logarithm
site:arxiv.org beam splitter counts Poisson characterization coherent states independent photon counts beam splitter thinning binomial splitter independence loss 2026
site:arxiv.org axiomatic derivation photon counting Poisson coherent state probability no-click consistency beam splitter temporal delay conservation law
site:arxiv.org characterization Poisson law splitting thinning independence Assunção Ferrari Nehring 2014 point processes
site:arxiv.org beam splitter photon counting cross talk branching compound Poisson Borel distribution optical photon number resolving silicon photomultipliers 2026
site:arxiv.org characterization random sum independence Bernoulli split Poisson theorem Raikov thinning generating function 2026
"discrete infinite divisibility" compound Poisson theorem Feller probability generating function theorem Katti PDF
"A Characterization of the Poisson Process revisited" doi Nehring theorem 2014
"compound Poisson" "photon counting" total generating function identification decompounding p0 p1 emptiness singles probability zero one jump counting dead time quantum optics
~~~
