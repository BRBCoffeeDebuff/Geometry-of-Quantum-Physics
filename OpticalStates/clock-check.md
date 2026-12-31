# 36H · Compare two prepared waves

[Picture](clock.md) · [Proof](clock-proof.md) · [Frozen comparison](clock-protocol.md) · [Replay](README.md#replay)

## What a device would report

Use a calibrated periodic comb with a common phase, a passband without the zero mode and a fixed observation period. Subtract a reference by calibrated coherent displacement. Record an empty gate as a pass, retaining every launch. Calibrate the initial cosine primitive against a blank for mean detected number one, with the same collection efficiency per quantum over the relevant band. Then prepare its disk-transformed primitive at $b=.6$ using the derivative prescription. Independently measure the complex carrier spectrum, drive work, spectral efficiency and background. Hold calibration fixed. An ideal coherent receiver has Poisson counts, so its empty fraction is $\exp[-\sum E_n/(\hbar\omega_n)]$ at unit efficiency, the action result directly. An ordinary energy-proportional Poisson counter with the same initial empty fraction gives $\exp[-E/E_{\rm initial}]$. A classical stochastic counter with the first spectral weighting also reproduces the first law. This comparison tests spectral response and preparation.

[Primary predictions](clock-test.csv) are .367879 and .119433. For 155 independent launches, reject the action prediction in favor of the energy prediction below .2436562047191 and the reverse above it. Under either named model, allowing at most .002 total adverse absolute probability bias per model, Hoeffding gives directional risk at most .00975. This is a classifier between two calibrated points. Values far from both warrant checking both. If efficiency variation, residual phase error, missed gates, source drift, memory or dark counts exceed the bound, the claimed risk lapses. Use an external launch log. Bound ambiguous gates adversarially and space launches beyond recovery. The calculation conditions on an independently secured systematic bound. Reserve extra risk if estimating it statistically. No other setting is confirmatory. There are no experimental observations.

## Checks and failures

Run [clock.py](clock.py) and [clock_plot.py](clock_plot.py) as in [Replay](README.md#replay). Deterministic double precision, no random seeds. The code samples the transformed real primitives before computing any costs. The independent energy calculation uses the analytic clock rate and the carrier. No grid site is a trial.

* [Six histories](clock-data.csv) include the held-out disk parameter .37 and ripple .23. Both disk quadratures give unit action. Their energy at .37 is 1.31723. Ripple .4 gives actions .725632 and 1.432782. At .23 the average is 1.026363. A Bessel series through $|j|=45$ checks each ripple average. The omitted coefficients are negligible at .4 by $|J_j(x)|\le e^{x^2/4}(|x|/2)^j/j!$ for $j\ge0$ and integer-order reflection.
* [Time grid](clock-mesh.csv) refines from 16 to 16,384 points. The converged Fourier identities and derivative energy checks use absolute tolerance $10^{-9}$. A separate discretization of the filling gives $q_M=(M/\pi)\sum_k \sinh(\mu_k)|f_k|^2$ with $\mu_k=2\,\mathrm{asinh}|\sin(\pi k/M)|$. Interior rows decay as $e^{-\mu_k}$ by the square lattice Laplace equation. Half weight on the boundary horizontal bonds adds $\cosh\mu_k-1$ to the vertical flux $1-e^{-\mu_k}$. This has a separate mesh bias of $7.69\times10^{-8}$ on the .6 disk cosine at the finest mesh. It is not a $10^{-9}$ verification of the continuum filling.
* [Truncation](clock-cutoff.csv) discards true harmonics above $N$ without aliasing. The action missing is $b^{2N}[1+N(1-b^2)]$ by geometric summation. At .6 and $N=12$ this is .00004113. The energy deficit is .00056048. Count both effects within the bias allowance for a band-limited implementation.
* [Broken comparator](clock-control.csv) squares the action before exponentiation. Joint pass changes from .00573 to .00909 after one mix and returns after two. Both quadratic choices pass the mixer test. The clock test separates them.

## Why an exact proof can be a poor calibration

[Cross checks](clock-cross.csv) polarize four squared distances from actual sums and differences for each pair $(n,b)$. With arbitrary shift-invariant weights, the left minus right cross term in [the proof](clock-proof.md) is

$$
L_n(b)(w_n/n-w_1),\qquad L_n(b)=n(1-b^2)b^{n-1}.
$$

An absolute error $\eta$ in each of the four negative log probabilities costs at most $\eta$ in the difference, hence up to $\eta/L_n$ in the comparison of weights. A fixed .6 clock gives $L_{80}=1.52\times10^{-16}$. One computed cross term is zero, even though the absolute tolerance passes. No useful relative accuracy survives.

Maximizing $L_n$ by differentiation gives $b=\sqrt{(n-1)/(n+1)}$ for $n>1$ and the trivial shift at $n=1$. Then $L_n\to 2/e$ but the maximum rate $(1+b)/(1-b)$ grows as $2n$. Moreover the unscaled comparisons have exponents of order $n$, making passes very rare. Reducing the high note's primitive amplitude by $\sqrt n$ brings the exponent down to order one at a further cost of $\sqrt n$ in sensitivity. Conditioning of the Fourier identity and the cost of observing passes are separate constraints.
