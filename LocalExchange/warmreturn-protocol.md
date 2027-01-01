# 75U · Can four reverse rates detect unequal deposits without a calorimeter?

1 January 2027 UTC · [Source 944c6c70](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/944c6c70a871551ca647efab9c1bc6b82beb96cd) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Test the ambiguity in [75T](sameflag.md) by running the inverse on independently thermalized local and other stores. Assume a fixed input energy, known pure ready state, fixed forward unitary that conserves bare energy, a specified marked output, and an independently matched adjoint. The observable is the **unconditional** probability of recovering the original input and blank at each of four combinations of two inverse temperatures. Check whether a ratio of products cancels the two unknown partition functions, leaving a test of whether the forward deposit conditional on the specified mark is constant. Distinguish a fixed amount from its numerical value.

* [Jarzynski and Wójcik, PRL 92, 230602](https://doi.org/10.1103/PhysRevLett.92.230602), [quantum derivation on pp. 3–4 after Eq. (10) through Eq. (14)](https://arxiv.org/pdf/cond-mat/0404475#page=3), use thermal transition weights and microscopic reversibility for two exchanging systems. They compare opposite heats and discuss work corrections. Here the forward state is a blank and a pulse, and only the reverse uses the thermal product. We require exact conservation on the accepted sector.
* [Frenzel and Sagawa, Eqs. (13)–(15)](https://arxiv.org/pdf/1609.08628#page=5), arXiv, and [conditional fluctuation theorems under imperfect detection](https://doi.org/10.1103/PhysRevResearch.7.013077) treat coarse hidden heat information and observed quantum trajectories. [29G](../LoopPhase/thermal.md) uses a thermal change of the **initial** preparation, and [72W](onepush.md) uses an independent work measurement plus a reverse clock average. Those results do not identify the **late** payment from forward marks. The Gibbs reweighting, convexity and cancellation of separate row and column factors in a cross ratio are standard.
* Searched heat exchange, hidden heat inference, temperature swapping, detailed balance, thermometry, emission reciprocity, moment bounds and later work. Public preprints and indexes, incomplete citation access. No priority claim for this application.

## Checks set before calculation

Use the four rates from the two hidden partitions at equal mean in [75T](sameflag.md), with dimensionless inverse temperatures .4 and 4.4 in units of inverse incident energy. First check a minimal finite receiver, and then the full write with its degenerate memory included. Compare spectral reweighting with direct unitary reversal, coherent degeneracies, asymmetric spectator levels, arbitrary additive energy offsets and independent detection loss factors. Target agreement within $10^{-8}$. Break the assumptions of a fixed total, thermal independence and a matched reverse operation. Check how much is learned about the distribution and about action at fixed carrier frequency. Compare ordinary quantum and classical predictions for matched ensembles and the same raw binary measurement.

Set the sample count after evaluating the rate scale and before synthetic sampling. Use the smaller receiver for a single prospective comparison, 20,000 repetitions and seed 75021. Independent binomial rates, all trials, one-sided family risk .001. Include a nonfactorizing calibration control, losses and rare or zero counts. Any additional temperature choice is exploratory.

## Design fixed from the rate scale

In the minimal example each store has energies $0,.25,.5,.75$ in units of the input. At the coldest pair the predicted return rate is .005601. Use 65,536 trials per cell, about 367 cold returns before inefficiency. Use a one-sided Clopper–Pearson endpoint for each rate with tail .00025. Multiply the lower off-diagonal bounds, divide by the product of upper diagonal bounds, and reject constancy only when this lower limit exceeds $\exp(.04)$. Allow absolute log distortion .01 in each cell beyond arbitrary separable positive rate factors. Record raw trial totals including misses. The guarantee is conditional on that calibration. Use a separate upper interval only as an exploratory precision calculation. Simulate factorized loss, adverse errors, a distorted table, the long memory at the same and larger sample count, and a rare-count case. No pooling across variants.

## Search log

~~~text
exchange fluctuation theorem characteristic function heat distribution two temperatures opposite thermal bias transition probabilities reverse measurement infer heat moments
"heat statistics" "transition probabilities" thermal preparation reverse process measuring heat without calorimetry varying temperature Laplace transform detailed balance
"temperature" reverse process thermal occupation "work distribution" infer heat from return probabilities partition function Jarzynski exchange fluctuation quantum jumps
quantum energy exchange reverse excitation measurement with thermal input bath infer deposited energy hidden sink conditional heat two temperature spectroscopic detailed balance photodetector
coarse grained fluctuation theorem unravel hidden energy transfers observed forward backward probability rates entropy production equality conditional distributions
thermal operations Gibbs adjoint reverse transition probabilities multiple baths reverse projectors heat fluctuation relations quantum energy preserving units
"photon" thermal emissivity reciprocity spectral response photovoltaic detector emission heat energy partition hidden kinetic energy fluctuation theorem
site:arxiv.org "Classical and Quantum Fluctuation Theorems for Heat Exchange" Jarzynski Wojcik
site:arxiv.org "Conditional fluctuation theorems" monitored quantum systems imperfect detection entropy
site:arxiv.org "transition probabilities" "heat" quantum fluctuation relation conditional expectation exponential heat environment microreversibility Petz
site:arxiv.org "heat generating function" "temperature" reweighting different temperatures experiment two baths transition matrix infer heat
site:arxiv.org quantum "detailed balance" "heat exchanges" "coarse" non equilibrium baths measurements temperatures
site:arxiv.org "hidden" quantum jump trajectories entropy production conditional fluctuation theorem backward likelihood heat emission
site:arxiv.org reconstruct distribution of heat baths calorimetry probe temperature estimating distributions fluctuation theorem energy measurements 2026
site:arxiv.org "work" "conditional" detailed fluctuation Crooks quantum transitions between energy eigenstates thermal operations ratio probability reverse
heat exchange "cross ratio" probabilities temperature swap thermal Gibbs detailed balance transition probability ratio of ratios partition functions fluctuation theorem
"partition functions" thermal probabilities "odds ratio" heat correlations multiple baths Gibbs cross ratio covariance statistical mechanics two temperatures
"reverse" "partition functions" "heat" quantum exchange, odds ratios detector temperature bias no measurement of energy four rates
"double ratio" Boltzmann factors Gibbs thermal spectroscopy population ratio activation energy calibration temperature methods cross-ratio
"exponential moments" sharp lower bound product moment generating function variance cosh symmetrized inequality moment generating function X and -X
"heat exchange" "probability ratio" emission absorption thermal light detector partition temperature calibration detailed balance two ensembles
~~~
