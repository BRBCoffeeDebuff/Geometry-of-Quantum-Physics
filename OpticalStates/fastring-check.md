# 44V · Independent circuit checks and an all-trial comparison

[First picture](fastring.md) · [Proof](fastring-proof.md) · [Protocol](fastring-protocol.md)

## Four checks on the same result

1. [Spectral construction](fastring-grid.csv) uses successively finer log-power samples. Fourier analysis of the logarithm gives the analytic logarithm of the zero-free factor. Recover its polynomial coefficients by differentiating the exponential series. The program calculates the derivatives of the resulting rational column at the nodes.
2. An independent search for a **lower** bound varies only the phases of a vector with moduli $\sqrt{w_j}$ and maximizes $-a^\dagger K_{\rm off}a$ using three initial conditions. Each candidate is a valid lower bound by positivity. There is no claim that the numerical search must find the maximum. On these examples it agrees with the constructed optimum within $10^{-7}$ on the finest mesh.
3. [Circuit realization](fastring-summary.csv) takes the measured delays and boundary Gram matrix, solves for an isometric coupler, closes its feedback paths, then solves the linear wave equations on a separate grid. Four-point frequency differences check the [individual derivatives](fastring-ports.csv). The [power table](fastring-data.csv) is obtained from the solved waves. The chord rule is evaluated separately as a check. This tests realization and forward prediction conditional on the design data. The numerical circuit is not an independent proof of optimality.
4. [Perturbations](fastring-spacing.csv) move one vertex of a triangle. Moving it by .01 radians increases the minimum sum by about .00004445 steps. The observed quadratic scaling is consistent with square-root stability. The [residual checks](fastring-residual.csv) insert delayed and diverted components. Hiding a dump port changes its contribution from signal to missing power while preserving the total deficit. Replacing $z$ by $z^4$ agrees at all three regular settings but changes the sum from 3 to 12 and the first moment from $2/9$ to zero.

## Failures and practical limits

* For nodes 0°, .25° and 250°, 64 samples produce a negative delay sum and a power error exceeding 200. The short mesh misses a near-zero in the prescribed power polynomial and fails to recover a passive factor. The 32,768-sample result gives 460.092532 steps and agrees with the independent lower bound within $10^{-7}$. The fitted feedback spectral radius is .99782. The regular solution is exactly a finite tapped delay in the mathematics. Tiny nonzero computed loop eigenvalues on the regular cases are sensitive to roundoff in a nilpotent matrix.
* In the first common-delay check we multiplied the column by $z$ but held the original complex endpoint vectors fixed in the comparison. The apparent regular-grid discrepancy exceeded 49,000 and increased with refinement. The new endpoint phases made an invalid singular subtraction. Multiplying output $j$ by the constant $\bar s_j$ restores the prescribed complex vectors, leaves all powers and group delays unchanged and gives the correct slack 3. These known output phases cancel from the final power prediction.
* With preset angles 0°, 80°, 236° the unweighted minimum is 3.23009. Charging the second port four times as much reduces its delay from 1.13363 to .60590 at the expense of the others. The total delay rises to 3.76939. At 60° its share changes from .86896 to .96367. A cost function can change a predicted power even with the same perfect routing settings. Its physical justification matters.

## An independent finite prediction

Use a three-output sorter with operating phases 0°, 120°, 240°. The exact minimum gives $(4,4,1)/9$ at 60°. The fourfold control gives $(0,0,1)$ at 60°. At finite slack a single unmeasured frequency can hide a resonance, so the primary test is an average.

Independently measure the reference delay, the three endpoint group delays and the full power in and outside the designated outputs. Include auxiliary channels when measuring the derivatives. Suppose the normalized sum is at most 3.01 and each unit endpoint column has leakage at most $e=10^{-5}$ from its assigned subspace. As in [44U](twodelays-proof.md) each pairwise overlap is at most $2\sqrt e+e$. For actual endpoints, now possibly nonorthogonal, $s^\dagger K s$ is at most
$$
 D=.01+2\sqrt3(2\sqrt e+e),
$$
since all six off-diagonal denominators have magnitude $\sqrt3$. Identity (3) still holds with the actual interpolant on the right and $s^\dagger Ks$ on the left. Replace each endpoint by its normalized projection onto the assigned port. Discrete Fourier orthogonality bounds the resulting root mean square column error by $\sqrt{2-2\sqrt{1-e}}$.

On a fresh independent launch choose $t$ uniformly over the circle. Let $A=1$ for the first output alone and zero otherwise, including misses and doubles. Retain all ports, times and flags. A normalized power fraction in $[0,1]$ can replace $A$. For $W=A\cos t$ the ideal mean is $2/9$ by the first harmonic. Using the amplitude comparison in 44U, $\langle |z^3-1|^2\cos^2 t\rangle=1$ and Cauchy–Schwarz, the observed mean is at least
$$
 2/9-\sqrt D/3-\sqrt{1-\sqrt{1-e}}-.005>.1554 .
$$
The final allowance includes phase and detector errors. The fourfold control gives at most .005. At 2,500 independent trials reject the stipulated near-minimum model below a mean .08, and favor it against the control above .08. Leave a tie undecided. Each one-sided conditional error is below .00089 by Hoeffding with margin .075 and range width two. At 1,000 trials this estimate fails .01. [Design table](fastring-test.csv) lists the bounds. This test checks an independent consequence of timing. The control also fails the direct clock check.

The calibration must include power collected during settling, frequency registration, derivative uncertainty, channel separation, count efficiency, dark events, multipair contamination, loss, recovery, gate alignment and drift. Establishing a derivative from finite samples requires a verified regularity or storage budget. Failure to certify the bounds removes the sensitivity claim. Only the randomized comparison is primary. No laboratory data.

## Replay

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Deterministic. Seven tables and the figure reproduced in a disposable directory.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B -W error OpticalStates/fastring.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/fastring_plot.py
~~~
