# Checking the clock-width test

[Reader](dualclock.md) · [Proof](dualclock-proof.md) · [Literature and protocol](dualclock-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B dualclock.py
OPENBLAS_NUM_THREADS=1 python3 -B dualclock_plot.py
~~~

Requires [53P](gateclock-check.md) and its integer target file. All products use the specified finite target rather than an estimate of the original infinite spectrum. A search over diagonal weights and gate combinations suggested the lower bound. Several rounded weights failed local positivity. For example, diagonal $(1,10,34,8,1,8,34,10,1)$ with off-diagonals 2 and 4 gives determinants −40 and −112 on interior windows. The stored test uses integer determinants and verifies all six blocks independently. The search has no role in certification.

[Full comparison](dualclock-data.csv) includes the previous two- and three-level constructions, pure wave, stationary mixture and new five-level realization. A direct transform at 32 and 128 phase points agrees within $2\times10^{-16}$ with trace sums. Exact rational checks cover the two required gates, the failed third harmonic of the specific construction and the spectral masses. The joint-state calculation checks energy labels and partial trace for the five-level realization. These are tests of conventional coherent and quantum propagation.

### One primary experimental comparison

Pass both measurement settings through the same fixed nine-mode projection. On independent, identically prepared launches choose either the shaped time gate in path two or a spectral sorter there. Keep every launch. Gate acceptance gives score 1, other events zero. For a spectral hit at $j$ assign $(w_j+12)/24$, with zero for all other events. The largest score is $45/24$. Use synchronized timing and an independently characterized spectral response. Bound the combined shift of the difference of means by .0002, including drift, crosstalk, timing error, source contamination, multiphoton events, missed counts, detector recovery and out-of-band response. This is a demanding assumption. Unknown light reaching the gate from outside those bins cannot be silently assigned zero.

For $n$ independent launches **per setting** reject the narrow-clock null for a measured difference above .000718. With $n=38{,}750{,}208$, each one-sided risk for the separated hypotheses is at most .01 by $\exp[-2n(.000518)^2/(1+(45/24)^2)]$. This is a sufficient, conservative sample size, assuming the stated hard calibration bound. The threshold uses one frozen witness, no best-of-many gate choice on the data. The third gate is a numerical control. A failure to reject leaves clock width unresolved. A violation challenges the conjunction of narrow initial support, energy conservation, source and reference isolation and the apparatus model. It would agree with standard quantum mechanics for the intended target.
