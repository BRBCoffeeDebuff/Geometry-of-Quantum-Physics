# 83C · Does any count-resolving qubit beat the shifted design at leading order?

1 January 2027 UTC · [Source 7f6523b6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7f6523b6f51b9705560682a23f922ae571c019ec) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

For the optical source of [83B](shiftedtarget.md), fix $\mu>2\log(2)/3$ and both portions nonzero. Require recording the early total before compression. Allow arbitrary early maps to a qubit plus classical flags depending on that count, and arbitrary later readings. No promise of perfect exclusion, no restraint on the number of flags, no shared entanglement, no additional link. Compare the leading excess over a joint receiver with the shifted-target coefficient from 83B. Either derive a uniform converse or identify a counterexample. Do not presume that an operation maintaining coherence between early numbers reduces to a count-resolving one.

* [Bandyopadhyay et al., Eqs. (3)–(4) and Theorem 1](https://arxiv.org/pdf/1306.4683#page=3), [published](https://doi.org/10.1103/PhysRevA.89.022336), provide dual certificates and optimality conditions. [Diebra et al., Eq. (5) and Lemma 1](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), give the exact symmetric target. Neither prescribes one early compression across all endings.
* [Bisio et al., Proposition 3](https://arxiv.org/pdf/1112.3853#page=6), [published](https://doi.org/10.1103/PhysRevA.85.032333), treat exact memory constraints by refinement. [Sentís et al., pp. 8–9](https://arxiv.org/pdf/2107.02127#page=8), [published](https://doi.org/10.22331/q-2022-02-21-658), analyze online symmetric identification. [Ji et al., Theorem 15](https://arxiv.org/pdf/2407.13728), [IEEE DOI](https://doi.org/10.1109/TIT.2026.3661340), treat a converse at exponent level for fixed hypotheses. See [83B searches](shiftedtarget-protocol.md) for sequential receivers. Searches under stability, posterior information, rank, approximate optimality, exclusion and asymptotics did not establish priority or identify an equivalent leading coefficient. Some citations accessible only in abstract or excerpt.

## Falsification and checks

Try to use the dual slacks to control departure from the optimal basis as the positive-error gap closes. Allow a general asymmetric perturbation and a different instrument at each reference power and early count. Account for nonzero probability of every ending. Verify the coercivity estimate with random feasible or deliberately suboptimal effects and probe the limiting quadratic penalty with asymmetric, off-curve perturbations. Include an invalid control that selects using the future ending. Check at least two signal strengths and a noncentral time cut. Compare exact finite truncations of the limiting variance and the unrestricted shifted upper calculation. Require discrepancies under $10^{-8}$ for direct matrix identities. Mark numerical conditioning at zero and any assumption needed to exchange limits. These tests concern a conditional mathematical prediction, with the same experimental limitations as 83B.

## Search log

~~~text
"quantum state exclusion" duality "Gram" asymptotic leading term restricted memory converse positive semidefinite lower bounds quantum memory Hilbert
asymptotic lower bound minimum error state exclusion approximate rank two fragment trine separable POVM stability quantum measurements near optimal dual slacks
"antidistinguishability" Bayesian memory restricted collective measurements sequential discrimination lower bounds adaptive quantum receivers
quantitative discrimination stability deviations from optimal POVMs near rank one extremal quantum measurement gaps dual slack
asymptotic information loss online state discrimination quantum memory optimal finite states unknown length number copies covariant uniform
"quantum memory" resource assisted discrimination approximate measurement near optimal lower bounds discrimination coherent measurements 2026
tensor compression quantum states for hypothesis testing fixed dimension memory simultaneous nearly optimal POVMs rigidity stability trine quantum exclusion
"minimum error" quantum exclusion near perfect quantum state exclusion quantitative lower bound asymmetric measured rank memory
performance gap sequential measurements entangled measurement quantum memory dimension discrimination lower bound average Bayesian copies
measurement disturbance relation robust optimal quantum discrimination POVM bound distance convex dual self-testing measurement norm
"Exclusion of quantum states" SDP robustness quantitative approximate exclusion Gram matrix state discrimination forbidden outcome bound
"near-optimal measurements" "quantum state discrimination" structural stability bounds slack matrices self-testing POVMs errors lower bounds
~~~
