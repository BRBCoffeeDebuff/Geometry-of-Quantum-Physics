# Checking one-bit transfer tests

[Reader](onesignmode.md) · [Proof](onesignmode-proof.md) · [Literature and protocol](onesignmode-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B onesignmode.py
OPENBLAS_NUM_THREADS=1 python3 -B onesignmode_plot.py
~~~

[Code](onesignmode.py) · [Figure](onesignmode_plot.py) · [222 rows](onesignmode-data.csv)

## Deterministic checks

Build oscillator matrix elements by integrating Hermite polynomials after substituting the squared position on the positive half-line. Opposite parities give an ordinary polynomial against an exponential. Compare 90 and 110 Gauss–Laguerre nodes, adaptive real-space quadrature at six indices, and the separate exact moment formula through the first 64 adjacent pairs. Tolerance $10^{-8}$. Exact monotonicity in the [proof](onesignmode-proof.md) covers all higher levels.

Fifty random isometries, two families of 41 extremizers each and eight loss and dephasing cases compare direct sign expectations on phase grids resolving the simulated finite support with the four-source weighted version and the analytic series. Seed 55606. Five unresolved grids and their resolved comparisons expose aliasing. The apparent unit floors on the aliased rows are deliberately **invalid**. Five rare bright cases suppress the false success of the field mean by the factor $r_k/\sqrt{k+1}$.

The table gives the normalized score, positive probability, two basis probabilities, Bell fidelity and delivery and Bell floors. The other column is the second evaluation, the resolved score on aliased rows or the lower confidence limit on sampled rows. Index labels the occupation, case number, chosen amplitude, grid size or number of launches as applicable.

## From simulations to a test

The last three rows use independent binomial counts with ideal success probability obtained from the position density of $(|0\rangle+|1\rangle)/\sqrt2$. Reported standard error is for the normalized score. A finite estimate can exceed one. Compute floors on these rows from a one-sided 99% Hoeffding lower score. Only a single comparison is proposed for actual certification.

With a calibrated phase-locked source, use a uniform angle for each trial, balanced homodyne and a zero-voltage threshold. Count a sign on every launch. Include all missed or defective records under a predefined conservative score rule. Treat fixed linear collection loss as part of the channel. Require an independent characterization of phase leakage to the channel, stray reference light, dark noise, mode matching, electronic offset, visibility and clipping. A voltage clipped after a reliable sign decision is harmless. A trusted homodyne sign effect on the whole allowed output space is a substantial assumption. In particular a finite local oscillator need not implement the ideal measurement uniformly on arbitrarily bright inputs.

Take one million independent trials. With error probability 0.005 the one-sided allowance on the fraction is $\sqrt{\log(200)/(2\cdot10^6)}<0.001628$. Reserve 0.005 for joint calibration uncertainty. If the total upward bias is certified at most 0.001, an observed 0.899 gives a true lower limit of 0.896372 and a delivery floor above 0.948. Preselect rejection of the hypothesis of at most 90% one-photon delivery when the lower delivery bound exceeds 0.90. Other tests are exploratory. The 89% worked example in the reader uses a population rate.

This tests a conventional quantum transmission channel given the source and measurement. A device that learns the setting independently can send bright coherent waves aligned to it and exceed the bound. A classical source producing an already phase-labelled continuous wave is a different input. The theorem does not infer bare photon quantization from a sign alone.
