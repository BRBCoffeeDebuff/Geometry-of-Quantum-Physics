# 82Z · Does the relative cost of a qubit vanish for bright references?

1 January 2027 UTC · [Source 9b1c9c11](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9b1c9c116c49eeedde2410a23841ca6bf59894a9) · [Plan](../RESEARCH_PLAN.md)

## Screen and question

Take the instrument of [82W](twokept.md) with its smaller root, and independently optimized last readings as in [82X](weightspectrum.md). With a fixed fractional temporal split in the open interval, does its wrong-exclusion probability divided by the [82U joint optimum](referenceprice.md) tend to one as reference mean $R$ grows, signal mean $\mu>2\log(2)/3$ fixed? Both errors tend to zero, so matching an exponent alone would be insufficient. Look for a bound of order $1/R$ on the relative excess. Check whether it is sharp. No new model of the source or the reference.

* [Diebra et al., Eq. (5)](https://arxiv.org/pdf/2503.02568#page=3), [published](https://doi.org/10.1103/2k5d-bprn), solve the pure group orbit before the early measurement. [Johnston, Russo and Sikora, Theorem 5.1](https://arxiv.org/pdf/2311.17047#page=13), [published](https://doi.org/10.22331/q-2025-02-04-1622), include the exact zero criterion in the circulant case. [Roy et al., Theorems 7 and 10](https://arxiv.org/pdf/2601.14410#page=7), preprint v2, concern many copies and activation, including a threshold with equal real overlaps. Here the per-copy overlap is complex, changes with the reference and tends to one.
* [Ji et al., Theorem 15](https://arxiv.org/pdf/2407.13728), [IEEE DOI](https://doi.org/10.1109/TIT.2026.3661340), give a converse for asymptotic exclusion exponents. The states in our fluctuating-count test change with $R$. We need a ratio and a specified memory restriction.
* [Sentís et al., pp. 8–9](https://arxiv.org/pdf/2107.02127#page=8), [published](https://doi.org/10.22331/q-2022-02-21-658), ask about online identification of trines with unknown length. [Manna and Bhowmik, Theorem 3](https://arxiv.org/pdf/2602.15452#page=7), preprint, treat perfect exclusion of product states using local operations and classical communication. We send a qubit and optimize error. See [earlier screen](lastphoton-protocol.md) for the exact coherent storage problem. Checked references and follow-up searches by title, exponent, memory and physical formulation. Some citing records were snippet only. No priority claim.

## Checks fixed before deriving the rate

Use the count geometry near the perfect-exclusion threshold. Control rare early counts and totals outside that neighborhood in the *ratio*. Resolve integer rounding of the last nonperfect count. Compare a predicted coefficient or upper bound against an independent numerical optimization of late weights. Include both roots and a fixed nonoptimizing design as a control. Primary settings $\mu=0.5$, equal portions, $R=64,256$ (earlier data), then extend at least to $R=16384$. Hold out stronger signals and a later cut. Try removing the signal threshold and the fixed-split assumption. Preserve failures. Separate truncation, spectral rounding, statistical uncertainty and finite-power trends. Require agreement with the earlier positive primary error rates within $10^{-10}$ absolute, and an independent high precision check on the near-threshold calculation if subtracting nearly equal quantities. Use no fitted coefficients. This is an analytic receiver comparison under ideal quantum operations. The [82Y](fullpulse.md) experimental test and its limitations remain in force.

## Search log

~~~text
quantum pure state exclusion overlap threshold coherent memory asymptotic exponent trine phase reference antidistinguishability
"quantum state exclusion" large deviations repeated states sequential optimal receiver error exponent symmetric pure qubit
"antidistinguishability" "exclusion error" asymptotic rate prefactor pure states threshold singular values
"sequential" measurement optimal pure states trine local discrimination ratio collective error exponent qubit memory
diamond exclusion bound unknown number of copies online discrimination quantum memory trine asymptotic
"phase reference" coherent states optimal discrimination asymptotics finite reference trine symmetry phase randomization
"state exclusion" error ratio asymptotics limited quantum memory coherent quantum data gathering receiver
pure state antidistinguishability minimum error overlap exclusion threshold tight bound "Gram matrix" 2026
sequential measurement "strong asymptotics" Chernoff exponent prefactor quantum hypothesis exclusion ratios relative gap
relative phase ternary exclusion finite energy reference coherent states sequential quantum receiver large photon numbers optimality
"near-optimal" "quantum memory" collective measurement pure states "online" discrimination endpoint
"quantum state exclusion for group-generated" Diebra followup optimality state exclusion trine sequential local operators 2026
"Quantum state exclusion with many copies" preprint DOI antidistinguishability cited by tensor bound 2026
"Barycentric bounds on the error exponents" exclusion overlap relative entropy follow-up exclusion exponent exact
"online" "quantum state discrimination" optimal sequence unknown copies qubit memory pure adaptive Gram matrix trine
"optimal measurements" quantum state exclusion three states analytical solution antidistinguishability lower bound error pure 2026 common overlap
"antidistinguishability" threshold Gram "coherence" unambiguous multiple exclusion number of copies projector Johnston Russo Sikora 2026
"Quantum data gathering" efficient memory discrimination "error exponent" multiple copy pure states collective receivers error ratio unknown length
~~~
