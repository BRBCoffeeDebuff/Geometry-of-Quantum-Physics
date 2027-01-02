# One factor for a whole train

[Reader](lastpulse.md) · [Proof](lastpulse-proof.md) · [Literature and protocol](lastpulse-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B lastpulse.py
OPENBLAS_NUM_THREADS=1 python3 -B lastpulse_plot.py
~~~

Requires [53U](energywalk-check.md) and its input. [Length sweep](lastpulse-data.csv) compares direct enumeration for lengths 1–3, powers of a stochastic matrix and a separate backward propagation using the survival matrix divided by its principal eigenvalue. Numerical disagreement stays below $5.2\times10^{-11}$ through length 32,768. The log survival column keeps track of how small the benchmark gets. The ratio for the four-step nine-tone device is about .982 versus .01251 for the locally normalized device at length 4,096. Log survival is then about −19.13.

[Rates](lastpulse-rules.csv) separate a change at the first slot from errors repeated forever. In the nine-tone case flipping every nonzero shift changes the wave strongly without affecting any individual tone sequence probability. In the biased three-tone case this attempted control fails to alter the fidelity since the number of nonzero unit steps has the parity of the endpoint. A held-out fair walk at steps ±1 on five sites gives .97140 and 1 on successive large even and odd lengths. The primitive-limit column is inapplicable there. Changing the store asymmetry and applying drift separately check orientation.

### Read the very first pulse

The [first-slot table](lastpulse-first.csv) gives the event on which local normalization has larger probability. Use only the biased example with nominal down, stay and up probabilities .2, .3 and .5 and available energy $J=3,H=2$. The two rules give .5 and .36355 for an upward step. These are ordinary engineered wave weights or single-excitation probabilities. Fix threshold .432 before data. With total absolute bias bounded by .01 and 700 fresh independent launches, one-sided Hoeffding error for either comparison is below .01 since both margins after bias exceed .0579. Independently calibrate levels, frequency response, source purity, initial energy, off-bin counts, misses, background and drift. Treat no report as zero and retain every launch. A failed prediction rejects the corresponding fixed coupling under these conditions. This test is cheaper than a collective fidelity measurement and cannot verify its optimization by itself.
