# 41S · Spectrum check for the same experiment

[Reader guide](lastterm.md) · [Derivation](lastterm-proof.md) · [Screen](lastterm-protocol.md)

## Independent calculations

[Code](lastterm.py) evaluates the finite matrix, its Gram matrix and the shifted triangular polynomial. Separately it samples the scalar function $g(k)/\sqrt{k}$ at **sums** of frequencies, weights by the square roots of the two integration weights and computes singular values without supplying the orbital functions to the decomposition. A one-dimensional quadrature checks the pulse norm separately. No random seed or fitted parameters enter.

* [42 finite matrices](lastterm-data.csv) through 16 pairs, including both endpoints. The largest norm, spectral, Gram or shift residual is below $6.3\,10^{-16}$ against $10^{-9}$. [Coefficients and probabilities](lastterm-coeff.csv) use the whole normalized wave.
* [Continuous kernel](lastterm-grid.csv). Vary cutoff in units of $1/\tau$ at 96 nodes per dimension, then vary node count at cutoff 40. The one-dimensional cutoff excludes frequencies above the limit. The two-dimensional square still accepts some larger sums, explaining different truncation biases. At cutoff 40 and 144 nodes the largest singular discrepancy is below $1.1\,10^{-12}$ against $10^{-7}$, including the held-out five- and six-pair cases. At 12 nodes the four-pair leading amplitude is only .519 instead of .980. No renormalization hides this failure.
* [Plain truncation](lastterm-plain.csv), [spectrum](lastterm-modes.csv) and [signed amplitudes](lastterm-profile.csv). Before normalizing, the trial uses $h_j=a^j$ through the last term. At the four-pair example the weakest amplitude misses by .06171. At the equal endpoint the intended matrix is proportional to reversal. The naive version retains every earlier term.

## What an instrument must verify

Use the same experiment and rejection rule as [41R](fourlinks-check.md) after calibrating the two singular orbital frames in the actual stream. The free preparation, calibrated pairwise control and measured occupation pattern are unchanged up to orbital rotations. The direct angle, rigorous ceiling and exchange success are identical. Count this as **one** proposed test. The construction supplies a target and no independent evidence.

For normalized waves in the same calibrated register the trace distance between their pure projections is $\delta=\sqrt{1-|\langle g,g'\rangle|^2}$. The operator norm of the difference of the rank-one success effects is also $\delta$, unchanged by tensoring with identity on fixed auxiliary modes. Hence replacing the desired verification wave by the realized one consumes at most $\delta$ of the probability-bias budget. If using the entire .000013336 allowance for this alone, a sufficient squared overlap is above $1-1.77\,10^{-10}$, leaving no meaningful margin for other errors. The plain truncation gives about .129 in trace distance. Changes of the measured subspace, unobserved bands, leakage and analyzer errors need independent characterization. A measured power spectrum alone cannot calibrate the complex orbital frames.

[Replay all eight studies](verify_shapes.py) or run at the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/lastterm.py
python3 -B OpticalStates/lastterm_plot.py
~~~
