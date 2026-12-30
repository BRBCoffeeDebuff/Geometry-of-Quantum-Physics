# 43B · Power comparison and a possible bench test

[Protocol](meanpower-protocol.md) · [Proof](meanpower-proof.md) · [Solver](meanpower.py) · [Plot](meanpower_plot.py) · [Replay](README.md#replay)

## Finite check

Use a ring of duration $2\pi$ in time units, $a=1,\gamma=1/4$. Frequencies $n=1,3$ by default, $2,7$ held out. The basis has 24 levels per oscillator. Set $P=\sum n b_n^\dagger b_n$ and $J(0)=\sum g_n\sqrt{n/(4\pi)}(b_n+b_n^\dagger)$. Evolve the state by its full diagonal generator. Average the signed trace before squaring. Compare the periodic time integral to a separate adjacent-occupation contraction $\sum n g_n^2|\langle b_n\rangle|^2$. The zeroth Fourier coefficient is exact in ideal arithmetic at more than twice the largest frequency. This regulator tests normalization and examples. It lacks continuum line locality.

* [Three grids](meanpower-data.csv) at 16, 32 and 64 points agree within $8.1\times10^{-15}$, tolerance $10^{-10}$. The held-out coherent packet with amplitudes $.7+.2i,.4-.87i$ has energy 7.4783 and fraction 1. At frequencies 1,3 deleting the upper field component while retaining its energy gives .16155. The zero-energy ratio is undefined.
* [Small superpositions](meanpower-weak.csv) follow $1-u$ down to $u=10^{-7}$. [Refining the occupation cutoff](meanpower-cutoff.csv) for amplitudes $1.7,.8i$ raises the fraction from .473 at two levels to within $10^{-10}$ of unity at 32 levels. A finite nonvacuum truncation need never reach equality.
* [Failed controls](meanpower-break.csv) include the nine-point alias of the held-out packet, giving an apparent 1.4543. The derivative alternative reaches 46.55 for an upper-frequency weak packet at 7. The independent gain error gives 1.21 and reducing squared gain to .8 passes the inequality. Number and random-sign controls give zero mean power. There are no random seeds, independent experimental trials or sampling errors in these numerical integrals.

## What to measure

Prepare a single phase-locked mode in a coherent state of real amplitude 1, one mean quantum above vacuum. Interleave sign-randomized pulses for the zero-mean control. Independently calibrate total excitation at the measurement plane by average absorbed energy with blank subtraction, including losses and pulse tails. Project a balanced homodyne record onto one fixed normalized real trace aligned to the mean. Divide by the square root of the independent energy. By Cauchy–Schwarz a mean projection above 1 violates the budget. Include every trigger. A real signed matched projection avoids estimating a positive noise bias from the square of a single trace.

For one preselected test assume independent Gaussian shot errors of known standard deviation at most .5 in these units (ideal quadrature $(b+b^\dagger)/2$), and a hard combined systematic bound .02 on the mean after normalization. At 904 pulses reject above $1.02+.5\,\Phi^{-1}(.99)/\sqrt{904}=1.05869$. Worst-case size is .01 and power at a true ratio of amplitudes 1.10 is .9000 even with adverse bias. [Sensitivity](meanpower-sampling.csv) gives alternative design budgets, not extra tests. The sign control is diagnostic. If calibration has a statistical failure probability, allocate part of the size to that event and recompute. Measure bandwidth and phase drift independently and confirm noise with blanks before using this count.

Classical identical pulses with matched receiver noise and a standard coherent mode agree. An excess first challenges the calibration, complete energy accounting or this receiver model. Agreement on that preparation cannot establish the inequality over all superpositions or distinguish fundamental theories.
