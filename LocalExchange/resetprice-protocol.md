# 79U · How much energy has to cross to make consecutive answers look fresh?

1 January 2027 UTC · [Source 4280ecd4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4280ecd49e39ab785754974b8cf4538d36d04eb6) · [Plan](../RESEARCH_PLAN.md)

## Literature and comparison class

Let [79S](conefill.md) and [79T](thirdload.md) hold during each gate. Allow actual energy transfer between the pads **after** one load is paid and **before** an independent new split is set. With one total pulse in the two stores and no third supply, ask for the least gross energy traffic compatible with independent answers at all splits. Seek a bound from two payment labels and a setting even when exact budgets and response laws are relaxed.

* [Vallander, the one-dimensional Wasserstein identity](https://doi.org/10.1137/1118101), Theory Probab. Appl. 18, pp. 784–786, treats the minimum mean absolute displacement of distributions. The specific uniform intervals here only require the triangle inequality for means and an affine map. [Mihailescu and Urbański, Def. 5.1, Eqs. 5.1–5.2](https://arxiv.org/pdf/1907.13476#page=23), [ETDS](https://doi.org/10.1017/etds.2020.42), describe generalized Lüroth systems with affine inverse branches. Rescaling a selected interval to produce a uniform residual number is prior mathematics. [Randomness recycling](https://arxiv.org/pdf/2505.18879#page=9), preprint, Table 1.2, illustrates the risk of correlations in a different digital model.
* [Proesmans et al., finite-time erasure](https://arxiv.org/abs/2006.03242), [PRL 2020](https://doi.org/10.1103/PhysRevLett.125.100602), bound work under specified thermal dynamics. Here the cost is energy crossing a boundary, even when moved reversibly. It is neither heat production nor the work of forgetting a bit.
* [30Q](../Absorption/balance-proof.md) already minimizes traffic subject to a known word of payments with equal initial illumination and permissive within-gate transfers. [79T](thirdload.md) disallows all transfers. The change here is a requirement to prepare a balance **before the next unknown split**, for all earlier public records. [74Z](fairmemory.md) addresses fair output with different hidden state constraints.
* Searched in optimal transport, Bernoulli shifts, optical counts, residual randomness, control and erasure. The SIAM result was located by bibliographic search. The full citation graph was not available. Claim only a conditional price and a specific observable inequality.

## Registered test

Ideal target at fraction $q$ is an A payment of probability $q$, exactly one payment on every trial, with independent answers given a prescribed list of splits. Test a candidate price $q(1-q)$ after the first payment and $1/6$ for uniform splits. Check nonuniform initial allocation and the failure of merely preserving the unconditional law. Compare a reset using only an affine transformation of the existing balance, a fresh independent draw, zero reset, and a reset informed of the next setting. Distinguish attenuation of record dependence from the production of individual action units.

For two fresh uniform splits let $Z$ be the first paid pad's first share plus the indicator of a paid repeat. If there is no reliable sole first payment score zero, and if only the second fails keep the first share. Try to bound
$$
 EZ\le(2-h)(C+2-2h)+E M ,
$$
where $M$ is the gross energy crossing between the gates, the initial store cap is $C\ge1$, and the paid amount lower bound is $h\le1$. Check the need to settle before setting two. For $C=1.005,h=.995, EM\le.025$ and combined adverse score bias .008, test above 1.093 over 9,000 independent pairs. Verify size and miss below .01 against at least .985 independent clean single-photon probability per gate with correct conditional rates. Report all aberrant patterns.

Use seed 79021, at least 350,000 pairs per retained simulation, tolerance .005 for averages. Check the ideal conditional price by a separate transportation linear program on matched grids to $10^{-8}$. Include a deliberately biased start, a stress test of early knowledge, endpoints, and a finite-resolution failure. Probe at least 30,000 store and debit combinations for the imperfect bound. Compare with [79S's counting benchmark](conefill.md).

## Search log

~~~text
site:arxiv.org cost restoring uniform random number after Bernoulli outcome continuous random variable coding arithmetic coding randomness recycling threshold quantile sampling
site:arxiv.org piecewise linear full branches random Bernoulli map binary shift skew tent map arithmetic coding uniform expansion probability p 1-p independence
site:arxiv.org optimal transport minimal reset measurement feedback thermodynamics erasure information partial control work one dimensional Wasserstein distance W1 distribution thermal bit
site:arxiv.org repetition independent outcome local energy conservation two detectors resetting hidden charge energy reserves threshold detector optical signal
site:arxiv.org probability integral transform conditional distribution sequential randomized Rosenblatt transform generating independent uniform numbers
site:arxiv.org one dimension L1 Wasserstein distance CDF integral Vallander quantile formula minimal transport monotone rearrangement
site:arxiv.org stochastic thermodynamic cost feedback measurement optimal transport memory reset finite time Landauer erasure Wasserstein speed limit
site:arxiv.org beam splitter quantum randomness detector energy carry modulo avalanche afterpulsing hidden measurement response estimate temporal correlation detector photon threshold conservation
site:arxiv.org skew tent map i.i.d. Bernoulli source chaotic coding piecewise linear map entropy generator inverse arithmetic coding chaos sequence independent symbols
site:arxiv.org "arithmetic decoding" generalized shift Bernoulli map return interval random bit generation rescale
site:arxiv.org Bernoulli skew tent map chaotic binary source independence uniform invariant probability entropy rate slopes
"Bernoulli shift" map random number generator compare to p rescale uniform sequence probability arithmetic coding p map generating random bits
"Wasserstein distance" "Vallander" distribution real line theorem integral CDF DOI
site:arxiv.org 1-Wasserstein distance quantum measurement feedback discrete resetting thermodynamic cost current underdamped finite time transport total flux
site:arxiv.org local heat exchange resetting measurement correlations sequential transport positions W1 quantile cost systems battery
site:arxiv.org online randomized threshold Bernoulli bit exact recycling common uniform random bit rescaling arithmetic decoder sampling 2026
site:arxiv.org optimal transport formula minimal transport Lorentzian exchange W1 cap bounded speed necessary and sufficient monotone quantile coupling Wasserstein infinity
site:arxiv.org measure-preserving Bernoulli random maps expanding map information loss sorting conditional measurement classical chaos memory control no cloning intensity
"generalized Lüroth" Bernoulli affine independent digits uniform invariant number theory unit interval full branch probability distribution Luroth maps
"Generalized Lüroth" "independent" symbolic itinerary uniform invariant measure piecewise affine Lüroth ergodic Bernoulli probability branches theorem
site:arxiv.org skew generalized Lüroth map distribution digits independent uniformly distributed numbers preserving Lebesgue theorem GLS number system
site:arxiv.org skew product online transports W1 one dimensional cumulative distribution Vallander earth mover distance absolute integrals optical
~~~
