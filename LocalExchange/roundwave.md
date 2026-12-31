# 70G · When a round pattern implies a round spectrum

[Index](README.md) · [Prior work and test design](roundwave-protocol.md) · [Program](roundwave.py) · [Data](roundwave-data.csv) · [Checks](roundwave-checks.csv) · [Random sums](roundwave-sample.csv) · [Cutoffs](roundwave-cut.csv) · [Trials](roundwave-trials.csv) · [Replay](README.md#replay)

**A wave can look equally spread in every spatial direction while tagging north and south with different frequencies.** At equal times the tags are invisible. A time delay exposes them. When the spectrum is bounded and the intensity match stays rotationally symmetric at *every* delay, the joint distribution of wave vector and frequency must be rotationally symmetric after removing one common carrier.

The carrier matters. Adding the same wave vector to every component changes phase but leaves all pair matches unchanged. We can determine the center-relative spread under the assumptions below. We cannot locate the absolute center from those data.

![A delayed comparison reveals a hidden hemisphere label. Without a spectral cutoff even all pair intensities can be isotropic while the phase around a triple depends on direction](roundwave.png)

## Why the whole joint law follows the rotations

In spatial dimension at least two use the compact probability measure of [70F](bandtime.md). With a choice of signs write
$$
F(x,t)=\int e^{i(k\cdot x-\omega t)}d\mu(k,\omega),\qquad K=|F|^2.
$$
Assume $K(Rx,t)=K(x,t)$ for every proper spatial rotation R. Subtract the mean k and frequency, changing no K. We give a projection argument covering singular and discrete parts. The [radial factorization literature](roundwave-protocol.md) already covers important spatial cases.

Fix any real x and t and consider the entire functions $f_R(z)=F(zRx,zt)$ of one complex variable. Compact support gives exponential type, all have $f_R(0)=1$, and all have the same modulus on the real axis. Hence $f_R(z)\overline{f_R(\bar z)}$ is independent of R. Every zero of any factor belongs to the fixed discrete zero set of this product. For each such zero choose a small circle enclosing no other zero. The number of zeros of $f_R$ inside is constant by continuity and the argument principle, since none crosses the circle and the rotation group is connected. Thus **the factors themselves have identical zeros with multiplicity**.

Hadamard factorization now gives $f_R/f_I=\exp(az+b)$. Normalization fixes the constant factor to one. Centering gives $f'_R(0)=0$ for all R, hence $a=0$. Setting $z=1$ proves F is invariant. Uniqueness of Fourier transforms gives joint invariance of the centered measure. No choice among ambiguous one-dimensional factors was needed. In one spatial dimension reflection is disconnected and the argument fails.

At $t=0$ the centered F is real because a rotation sends x to its negative. It is the unique analytic square root of $K(x,0)$ with value one at the origin. Agreement near zero extends through all zeros. Taking the nonnegative square root everywhere can fold negative lobes. For the [example](roundwave-data.csv) the amplitude $.3\operatorname{sinc} r+.7\operatorname{sinc}(2r)$ does change sign, with $\operatorname{sinc}r=\sin r/r$. Thus the ideal equal-time table determines the centered spatial marginal, including the distribution of $|k|$. This is an exact inversion, with no claim of stable analytic continuation from noisy samples.

## Two counterexamples

**Only equal-time data.** Draw k uniformly on the unit sphere in three dimensions. Assign $\omega=\operatorname{sign} k_z$. With zero delay $F=\operatorname{sinc}|x|$. For a displacement of length r along z at delay t the amplitude is $\operatorname{sinc}(r/2)\cos(r/2-t)$ by integrating over the two halves of $k_z$. Along x it is $\operatorname{sinc}(r)\cos t$ by reflection. Thus radiality of the marginal does not apply conditionally at each frequency.

**No hard cutoff.** Use a random sum of unit wave vectors. The number is Poisson with mean $\lambda=.5$ and each independently has density $1+n_x$ relative to uniform sky area. Set all temporal frequencies equal. A single step has characteristic function
$$
g(x)=\operatorname{sinc}r+i j_1(r)x_1/r,\qquad
j_1(r)=(\sin r-r\cos r)/r^2,\quad r=|x|.
$$
The odd term follows by differentiating the sinc. The full amplitude $F=\exp[\lambda(g-1)]$ has radial squared modulus $e^{2\lambda(\operatorname{sinc}r-1)}$ yet has a nonlinear preferred phase. No linear carrier can remove it. Even the positive frequency measure of this example has finite exponential moments in every direction. The compact hypothesis is sufficient. The unrestricted inference fails.

A gauge-invariant check uses three collinear points $0,2.5e,5e$. In the centered radial case $F(2.5e)^2 F(-5e)$ is real. In the random sum its imaginary part is .115210 for e along x, changes sign on reversal and vanishes perpendicular to x. Conditioning the Poisson law on at most 12 jumps leaves the signal but permits intensity anisotropy at most $8\Pr(N>12)<10^{-13}$ by the same mixture bound as [70B](cloudloop.md). There is no uniform precision guarantee with unspecified cutoff.

## Independent checks and readout

The [program](roundwave.py) uses seed 70007. Direct hemisphere quadrature at 144 to 9,216 nodes checks analytic amplitudes and carrier invariance, with final discrepancies below $6\times10^{-15}$. Independent draws of 200,000 random sums per law check characteristic functions to five standard errors. The [cutoff table](roundwave-cut.csv) separates directional samples from the analytic tail guarantee.

[Proposed comparison](roundwave-protocol.md) uses the full three-state controlled cycle, with orientation randomized and the imaginary sign reversed for minus x. At .8 joint efficiency and fair signs on absence, the alternative mean sign is .09217 versus zero. Calibrate directional response, phases, independent preparations and reversal with real symmetric standards. Limit aggregate absolute mean bias to .005. Reject at 6,240 positive signs among 12,000 independent triples. [Binomial risks](roundwave-trials.csv) are below .000066 and .000000106 respectively. A violation challenges the joint premises, including rotational calibration. This is an engineered wave comparison.

**Decision.** With compact support and full delayed isotropy, the space and time problem reduces to a radial distribution and its frequency dependence. This is a simplification of the inverse problem. No relation between frequency and wave number has been derived yet.
