# 41F · Testing the ceiling and its assumptions

[Reader](neverpair.md) · [Theorem](neverpair-proof.md) · [Original comparison](neverpair-protocol.md)

## Worked example with coherence

On the periodic ladder use $U=R(\theta)W$, where $R$ is a real two-channel rotation and
$$
 W=\begin{pmatrix}
 \sqrt{1-s}&e^{i\phi}\sqrt s\, z\\
 -e^{-i\phi}\sqrt s\,z^{-1}&\sqrt{1-s}
 \end{pmatrix}.
$$
Here $s$ is the partial transfer probability, called p in the CSV. Only the top occupied level of the second stream and the lowest empty level of the first mix across the edge. This is [41A's construction](onepole-proof.md). The state is a vacuum plus one pair. Count the first harmonic of the normalized channel difference. The same-channel pair overlap with this difference has squared modulus $q=\tfrac12\sin^2(2\theta)$, from projecting the entrywise product of the two columns of $R$. Thus
$$
 \lambda=sq,\qquad |\gamma|^2=s(1-s)q,\qquad
 \beta^2=s\quad(sq>0).
$$
The relative phase rotates the mean, leaving occupation fixed. The grade of the state excludes a second lowering. At $\theta=45^\circ$ all positive $s$ saturate the coherent bound. At $s=1/2$ the chance of one is .25, the squared mean .125. Randomizing the phase independently would remove the mean and spoil the stronger inference from the averaged data.

An energy-selective rotation within one channel between levels $-1$ and $0$ gives $\sqrt{1-s}|0\rangle+e^{i\phi}\sqrt{s}|1\rangle$ of that channel's first density mode. Its $\beta^2=s$ but its single rate is $s$. It violates the proposed ceiling by leaving the local class. The comparison concerns the selected oscillator, so use the same normalized readout, rotating the oscillator basis downstream if necessary. The input to the measurement can also simply be prepared as this qubit.

A deliberately broken control retains the local class. A diagonal phase $e^{iA\sin\theta}$ on one stream and its inverse on another displaces the difference current coherently by magnitude $|A|/\sqrt2$ via the current commutator. Its mean number is $x=A^2/2$, $|\gamma|^2=x$ and $\Pr(N\ge2)=1-(1+x)e^{-x}$. The calculated $\beta^2$ is zero, yet the single probability is $xe^{-x}$. Even at $x=10^{-4}$ with only about $5\,10^{-9}$ multiples the coherent refinement fails if imposed without exact pair exclusion. See [controls](neverpair-broken.csv). A classical field with conditional Poisson conversion gives this same distribution. Under exact exclusion every such Poisson mixture must have zero intensity almost surely.

## Instrument and uncertainty

Use the swaps and full vector counts of [41E](several-check.md), in units of $\hbar\Omega$. In separate preparations, interfere the output with a calibrated reference in both quadratures to recover $\Re\gamma,\Im\gamma$. Check the reference phase, vacuum noise, conversion gain and loss independently. For a single mode test the polynomial $2\lambda^2+|\gamma|^2-\lambda$ to avoid division by a small rate. Propagate intervals for both quadratures and occupation. Without a phase reference retain the count-only bound. These are standard quantum predictions for this instrument.

The one primary comparison uses two accepted modes, a certified pair-free preparation versus a source giving .95 singles. The latter can be a prepared single transmitted with probability .95. Use all trials and score only exact singles, with invalid trials counted as failures. [Cut](neverpair-test.csv) at **127 or more out of 156** rejects the $2/3$ ceiling in favor of the higher alternative. Fewer rejects .95 in this comparison. With independent trials and independent absolute systematic allowances of .02 the Hoeffding risk in each direction is below .00987. The budget covers preparation, missed pulses, spurious singles, dead time and saturation, and must be checked separately, with calibration failure probability accounted for as well. No further confirmatory cuts were used. Failure rejects only the calibrated, pair-free, local free-stream model. In particular a finite observed run of zero doubles cannot supply the structural guarantee.

## Computational audit

[Solver](neverpair.py) uses [signed occupation moves](several.py) and [two-arm hops](resolved.py). At a fixed cutoff the top levels are built by antisymmetric products. For compressed real differences and complex Fourier combinations an independent calculation projects $\operatorname{diag}(p)-p p^\mathsf T$, derived in 41E. For the partial gate a separate calculation Fourier-transforms the matrix symbol, takes the Hilbert–Schmidt norm of the crossing and adds the squared boundary mean from the rotated occupied projector. The latter term cannot be dropped.

* [144 compressed cases](neverpair-data.csv), including nine-channel checks, have residuals below $1.4\,10^{-15}$ against the $10^{-10}$ tolerance. They include silent and disconnected channels. Numerical rank uses $10^{-11}$ on these examples only.
* [60 partial gates](neverpair-coherence.csv) agree to $2.3\,10^{-16}$. [Clock sampling and depth](neverpair-grid.csv) are refined separately. Undersampling aliases negative harmonics into false promotions. The symbol has harmonics between $-3$ and $1$, so 64 samples cover all tested depths.
* The [figure](neverpair_plot.py) uses points for computed occupations. Lines and shaded regions are analytic. Neither the angle scan nor the oscillator bases represent independent statistical samples.

Reproduce with Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8. No random draws.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/neverpair.py
python3 -B OpticalStates/neverpair_plot.py
~~~
