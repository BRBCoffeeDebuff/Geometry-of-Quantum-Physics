# 36P · What the instrument would see

[Read first](factors.md) · [Equation checks](factors-proof.md) · [Predeclared comparison](factors-protocol.md)

## Vacuum and a pair

Interfere a two-mode superposition $(|00\rangle\pm|11\rangle)/\sqrt2$ with an independent coherent reference of real amplitude one in the shared phase convention. The signal, reference and three vacuum inputs feed a six-port lossless matrix. Use these first four rows on the three occupied input columns and complete the columns to a unitary with the vacuum inputs and guarded outputs as in [36A](rays.py).

$$
B=\frac12\begin{pmatrix}
i/2&i/2&1\\
-i/2&-i/2&1\\
1/2&-1/2&1\\
-1/2&1/2&1
\end{pmatrix}.
$$

The squared column norms are $1/4,1/4,1$ and the columns are orthogonal. In fixed source windows record the occupation on all outputs. Accept $(1,1,1,1,0,0)$ only. Count every launch in the denominator. This finite primary uses calibrated number resolution. The separate threshold analysis below checks the limiting argument used in the proof.

Standard passive quantum optics gives the two amplitudes from vacuum with four reference excitations and the pair with two. They have equal magnitude $e^{-1/2}/(16\sqrt2)$ and relative sign $\pm1$. The probabilities are $g=2e^{-1}/256=0.0028740581$ and zero. The finite geometric reconstruction gives exactly those same numbers. An incoherent classical choice between the two components gives $g/2$ for either sign, as does dephasing the quantum input. An ensemble of classical coherent fields with a specified nonnegative intensity law would instead average $e^{-\|v\|^2}\prod_{j=1}^4|v_j|^2$ for output amplitudes $v$ under independent Poisson detection. There is no such coherent mixture for the stated pure preparations, and no pulse model for clicks follows from a continuous action deposit alone.

## Risk budget

[Primary](factors-test.csv) is a binary classification of **one** blinded preparation fixed across independent launches. With unit efficiency at the stated plane and absolute systematic error bounded by $.01g$, choose plus above $g/2$ and minus otherwise. Hoeffding's bound $\exp[-2n(.49g)^2]\le .01$ gives 1,161,001 launches. A wrong classification rejects only the calibrated combination of preparation, matrix and readout at the specified risk. Probability estimates close to the midpoint can fit neither ideal recipe. The comparison is not a general goodness-of-fit test. All other variants are diagnostics.

Reference phase drift or unobserved distinguishability can wash out the cancellation. Calibrate complex transfer coefficients with independent wave scans, visibility with overlapping pulses, the two input amplitudes and higher occupations on separate preparations, and detector response including efficiency, dark marks, cross-talk, recovery time and overflow in the fixed windows. Propagate ranges jointly through the observed pattern law before unblinding. A state trace distance or total variation error $\eta$ can already consume $\eta$ of the event budget. If the bias bound fails, withdraw the nominal rule. No physical calibration data or independent guarantee of a strict cutoff is claimed.

## Computation

Run [factors.py](factors.py) and [factors_plot.py](factors_plot.py) as in [Replay](README.md#replay). Deterministic. Target $10^{-8}$ absolute.

* [Paths](factors-data.csv) sum creation paths through the completed matrix, compared with the coefficients times occupation factorial square roots. Reverse the pair sign in the **device** to exchange the hypotheses. Hold out the complex substitution $xy\mapsto(.35+.62i)xy$ using the principal square root in the first two columns. Path differences are below $10^{-13}$.
* [Threshold approximation](factors-taps.csv) sends a power fraction $t$ of each selected row to a separate on/off receiver, demanding four tap clicks and silence on every remaining arm. For $n_j\ge1$, the occupation weight before the taps is
  $$
  \frac{e^{-1}4^{-\sum n_j}}{2\prod n_j!}
  \left|1\pm\sum_{ij}\frac{B_{i1}B_{j2}}{B_{i3}B_{j3}} n_i(n_j-\delta_{ij})\right|^2 .
  $$
  This follows by applying the two signal creation columns to the output coherent exponential. Multiply by $t^{\sum n_j}$ and sum. Dividing by $t^4$ leaves the primary plus an error between zero and $t$ by normalization. At $t=1/4$ the raw rates are $1.2730\,10^{-5}$ and $3.7564\,10^{-9}$. At $t=1/64$ the scaled plus is within $.01g$ but the raw plus rate is only $1.73\,10^{-10}$. The primary sample size does not apply. The degree-20 sum misses at most $\Pr(\mathrm{Poisson}(1)\ge19)<4\,10^{-18}$ even after scaling, since the signal carries at most two excitations. Rows at caps 8, 12 and 16 isolate truncation from finite-tap error.
* [Tail](factors-tail.csv) sums actual three-row paths for the separate signed table. The finite-cut numerator at $\epsilon=.01$ is $-.0199$. The exact numerator is $2499.9801$. The raw event is positive after physical row scaling. [Distance and auxiliary](factors-gap.csv) checks both complex-analysis margins, then independently propagates all six-row paths including an extra occupation-four input. The signed prediction $-8.5982\,10^{-7}$ is an algebraic inconsistency with that extension, never an observed frequency.

A two-mode total-degree-two table has six basis columns, hence 35 real trace-fixed Hermitian parameters before positivity. The proof changes how positivity is tested. It leaves the conventional state size, optical calibration and all predicted observables unchanged.
