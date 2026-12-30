# Testing the scope of one uniform budget

[Reader](allstates.md) · [Proof](allstates-proof.md) · [Literature and protocol](allstates-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B allstates.py
OPENBLAS_NUM_THREADS=1 python3 -B allstates_plot.py
~~~

[104 rows](allstates-data.csv) · [Simulation](allstates.py) · [Figure](allstates_plot.py)

Compare the initial, average word, maximum word and unrestricted matrix costs by direct diagonalization. For the larger matrices the unrestricted price uses the full model space, a sufficient bound on the reachable states. For the five-dimensional example the nonconstant outputs and input span that space. This follows by taking their Fourier combinations in the offsets for each nonzero slope. At a normalized operator budget the code separately constructs the seven-block isometry and checks both compressed first and second moments. Exponentiate each setting directly and independently by spectral decomposition. Compute the eight binary outputs by a Hadamard transform. Compare a held-out setting $(-.71,1.31,.47)$ with the Fourier law. Use absolute tolerance $10^{-8}$.

The examples include 96 perturbed signed triples in independent complex bases with NumPy seeds 55540 through 55543. Four [55M controls](oneorder.md) exceed the uniform limit. Test a pure orientation, both orientations, the compressed reader and the same compressed model rescaled to the uniform limit. The last rescaling restores the price at the expense of a phase error of 6.33%. The compressed example before rescaling has zero phase error and wrong-count probability 0.37297757. Its average price 0.95257934 excludes using the average as a substitute. The maximal tested word costs 1.02062073, so this example does not exclude a maximum-over-words test. Blank bound entries denote inapplicable claims.

## Instrument implications

For independent bounded spectral calibration, $w,M\le10^{-4}$ and a known uniform bound $B\le1$ give $q\le(0.01+\pi\sqrt{.0002}/2+.02)^2<.00273$. Such precision needs a trusted finite-dimensional model with characterized coherent control phases. The direct inequality uses these calibrations even without any word test. A noisy finite phase test on its own is much weaker. Under the stated certified limits, in 1,000 independent trials at least 10 definite failures rejects the bound at one-sided 1% by an exact binomial upper tail. Include every launch, count ambiguous events as possible successes and propagate calibration and coherent control errors before rejecting. The stated threshold is for a fixed model and no other hypotheses.

A separate diagnostic could compare the two orders of two local switches or measure the price on prepared superpositions of word states. A controller acting outside the chosen state space, an unverified phase reference or unbounded generator tails would invalidate an exact ceiling. This distinction between a mathematical proof and a certified instrument remains a major cost of this proposal.
