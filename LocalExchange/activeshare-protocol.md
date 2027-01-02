# 92R · Which fraction of stations can expose a conflict?

2 January 2027 UTC · [Source c6e3a910](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c6e3a910960fefbd940f2a3f591a9f4cff77c3bc) · [Plan](../RESEARCH_PLAN.md)

## Choose a fixed fraction of the available sites

Use the [92P experiment](stationurn.md). Fix the incoming photon number law and a positive efficiency. This time let $k$ and $M$ grow with $k/M\to a>0$. Which target tables can be approached by arbitrary fixed responses? Ask for exact matches at each rational fraction, approximation for rounding, and a finite counterexample to extending an asymptotic necessity to a single experiment. Try to reduce the entire question to possible losses on the incoming count distribution.

## Originality checkpoint

* [Kella and Löpker, Indagationes Mathematicae 34 (2023), §3](https://arxiv.org/pdf/2202.10296#page=6) study the nested classes of binomially thinned laws and the least thinning parameter. [Mecke et al., Theorem 1](https://arxiv.org/pdf/1703.10000#page=6) classify unbounded thickening. [Berry and Lvovsky, Eq. (1)](https://arxiv.org/pdf/1010.6302#page=1) define the corresponding efficiency of a quantum state. Use the **number distribution**, which is weaker information than the full optical state. [Finite sampling and previous optical work](stationurn-protocol.md) remain prior.
* Searched by optics, inverse loss, count mixing, hypergeometric sampling and finite extendibility, including recent photon reconstruction work. The standard thinning invariant is not our invention. The issue is its exact operational meaning for selecting a fraction of stations whose local responses may share unbounded randomness. Access limited to indexed sources and manuscripts, no assertion of priority.

## Comparison before calculation

Use the same group-independence and matching requirements as [92P](stationurn.md) and [92Q](threeslips.md). Background-free theory, fixed positive efficiencies. Compare construction and direct linear feasibility at finite size using the original single excitation, the fair zero-or-two example and binomially attenuated number states. Include at least one nontrivial parent distribution, multiple photons assigned to one gate, a case where rounding is on the wrong side, and a check with no finite-mean requirement. Retain a counterexample when half-pulse reuse is broken. Tolerance $10^{-8}$, seed 92018.

Use [92Q's single registered comparison](threeslips-protocol.md) as the finite test if the source is the same. Do not import new nominal significance for scans across fractions or reinterpret the limit as finite data. State the effect of a fixed nonzero background per detector as the number of stations grows.

## Search log

~~~text
discrete count binomial thinning inverse thickening fixed fraction mixed binomial distributions closure characterization Kella Löpker theorem p thinning Cox Mecke unthinnable 2026
finite exchangeable binary urn sparse hypergeometric law sampling fraction limiting distribution partial exchangeability thinning Bernoulli extendibility thinning optical clicks
quantum optical click number reconstruction maximum efficiency Bernoulli inverse loss depth thinning single nonclassicality photon statistics pure-loss inverse generating function
p-thickable distributions convergence mixture binomial thinning fixed p on binomial thinning mixing Kella top inverse maximal efficiency nonparametric infinitely divisible count distributions optical deconvolution loss
maximal attenuation possible pure loss photon number probability inverse Bernoulli transform efficiency nonclassical depth quantum optics Berry Lvovsky
sampling consistency thinned hypergeometric fixed sampling fraction law limit binary exchangeable extendibility point processes subsampling large finite network sparse counts binomial mixed Poisson
classical simulation optical losses Bernoulli thinning inverse Fock vacuum mixture efficiency loss coincidence local detector field response hidden variables subset
~~~
