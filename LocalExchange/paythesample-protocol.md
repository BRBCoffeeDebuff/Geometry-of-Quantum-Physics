# 81W · How big a local energy reserve can make a sampled count real?

1 January 2027 UTC · [Source 10e6c040](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/10e6c0402269cf8051ee4d0c12bbd276910bc5f5) · [Plan](../RESEARCH_PLAN.md)

## Target

Use [81V](recount.md) with $n$ known excitations per pulse, an apparent sample of $m\le n$ and $L$ launches. Require actual local pad energies to have the product rescaled binomial law across a common splitter sweep with arbitrarily small fractions. Local energy inventories are bounded. No later supply, exchange or reset inside the block. Permit unknown initial fills, correlations between the inventories, coherent internal memory and arbitrary zero-energy information storage. Find the minimum common width of the two inventories. Compare known sharp initial fills. Demand a causal construction with no information about the later setting. Check separately what a finite number of observations can exclude.

## Closest results

* Navascués and Popescu [p. 6, battery model](https://arxiv.org/pdf/1211.2101#page=6), [PRL](https://doi.org/10.1103/PhysRevLett.112.140502), separate the pointer and clock from an energy-carrying battery. Chiribella and Yang [Eq. 13 and Theorem 1](https://arxiv.org/pdf/1502.00259#page=5), [PRA](https://doi.org/10.1103/PhysRevA.96.022327), give the block structure of energy-preserving operations. We apply spectral support to a complete local inventory and a stable energetic record.
* [76D](borrowed.md) and [81R](runningmiddle.md) already use the support and range arguments. [30Q](../Absorption/balance-proof.md) and [64I](sixaxes.md) treat transfers or signed block fluctuations of divisible inputs. [67Z](bankswap.md) uses hidden initial fills and feedback. None of those steps identifies an integer sample count with actual deposited energy. [81V](recount-protocol.md) covers the hypergeometric kernel, including [Latorre et al., Eq. 5](https://arxiv.org/pdf/cond-mat/0409611#page=2).
* Search included finite batteries, quantum measurement under conservation, Blackwell comparison, classical coupling and sampling without replacement. Indexed articles and accessible preprints only. No priority inference from omissions.

## Test design

Reference $n=5,m=2,L=1$, proposed maximum width **strictly below three** on each side in optical units. Primary splitter fraction .08. Compare all energy at the left with the exact allowed spectral tail, compute a one-sided .01 test and power for 200,000 trials. Keep all trials. Try an unknown phase, fresh stores, sharp known fills, the direct meter, a correlated sign and a single fixed setting. Independently enumerate subset schedules, optimize feasible costs over initial states with linear programming for small cases and simulate local energy books up to length 7. Held-out $n=2,3,4,7$, mixed splitter settings. Seed 81023, deterministic tolerance $10^{-8}$, .005 absolute sampling tolerance at full size.

## Search log

~~~text
site:arxiv.org bounded storage capacity energy conserving unitary local measurement spectral support energy change transitions quantum battery coherence initial charge
site:arxiv.org quantum energy conservation constraints implementing measurements finite battery capacity superselection state readout energy reference frame shift allowed work
site:arxiv.org detector single photon reservoir energy conservation local hidden variables memory photodetection feedback number resolving conservation law
site:arxiv.org hypergeometric coupling partial sum random subset balanced discrepancy Kolmogorov Smirnov two sample statistic range random bridge Kuiper
site:arxiv.org minimal buffer bounded inventory coupling probability distributions stochastic domination transport infinity common offset quantile width
site:arxiv.org comparison of binomial experiments deficiency garbling Blackwell Bernoulli Markov kernel hypergeometric exact simulation n m observation
site:arxiv.org quantum state transformations under conservation laws probability energy transitions support energy mode shifts battery energy preservation photon number 2025
site:arxiv.org quantum operation probabilities under energy constraint coherent superposition spectral projection extreme transition law amplitude energy reachability
site:arxiv.org finite reference frames local energy conserving operations measuring energy levels Wigner Araki Yanase battery bounded capacity outcome distributions
site:arxiv.org finite capacity discrimination repeated two party communication power local energy cost number measurement correlated memory 2026
site:arxiv.org "How energy conservation limits our measurements" work energy battery implementation capacity Navascues Popescu
site:arxiv.org "Optimal quantum operations at zero energy cost" block diagonal Kraus energy preservation
site:arxiv.org "universal quantum computation" energy requirement battery conserving quantum measurements repeatable cost 2025 2026
site:arxiv.org hypergeometric distribution random sampling without replacement finite population uniform subset partial sum permutation prefix distribution mass success
~~~
