# 83V · A turn in the delay plane tests subdivision

[Index](README.md) · [Prior work and test design](pulsezeros-protocol.md) · [Program](pulsezeros.py) · [Data](pulsezeros-data.csv) · [Simulated turns](pulsezeros-trials.csv) · [Mesh](pulsezeros-mesh.csv) · [Samples](pulsezeros-sizes.csv) · [Checks](pulsezeros-check.csv) · [Clipping](pulsezeros-clip.csv) · [Order](pulsezeros-order.csv) · [Replay](README.md#replay)

**A histogram with no gaps at all within a band can still rule out cutting a preparation into identical halves.** Imagine a box that reports a nonnegative energy on every launch. Two independent copies of a smaller preparation would add their readings. Can a measured histogram be the sum of two copies of some unknown histogram?

Here is a way to disprove that without guessing the smaller histogram. Turn each energy reading into an arrow. Rotate the arrow at a rate proportional to the reading, and damp it more strongly for larger readings. Average the arrows. Vary the rotation time and damping together around a closed path. If that average goes once around zero, two identical independent copies are impossible. Their average arrows would multiply and the total would have to turn an even number of times.

![Broad continuous energy bands. A damped delay loop winds once for one excitation, twice for two, and zero times for a coherent example.](pulsezeros.png)

This is a statement about **possible preparation sizes** within a specified family. The example has a continuous distribution of reported energies. Even a classical source that makes an ordinary random choice between two frequency bands could pass the one-turn test. It is crucial to distinguish a unit of preparation, a unit of energy on a particular launch and a universal unit of action.

## The measured loop

Calibrate a positive energy unit $E_*$, set $X=E/E_*$ and use

$$
F(z)=\mathbb E e^{-z X},\qquad z=u+i v,\qquad u>0.
$$

For every observed $X$ the two coordinates are $e^{-uX}\cos(vX)$ and $-e^{-uX}\sin(vX)$. These bounded numbers can be computed from the same records for every chosen $z$. No physical complex time or backward propagation is needed. In particular, $v$ is a dimensionless analysis variable. A real clock interpretation requires additional physics.

Nonnegative readings imply that $F$ is holomorphic for positive real part even with no finite moments. A counterclockwise simple contour in that half-plane, with no zeros on it, gives the integer

$$
W(F)=\frac1{2\pi i}\oint F'(z)/F(z)\,dz
$$

by the argument principle. It counts enclosed zeros with multiplicity. Under independent addition of readings $F$ multiplies and windings add. In particular $W=1$ excludes any identical decomposition of order two or higher. This part makes **no ordering or energy-to-action assumption**. It does not exclude unrelated independent summands, or correlations between supposed copies.

For independent additive background with the same law in a blank run, the signal turn is $W_{\rm full}-W_{\rm blank}$. One never divides by a noisy estimate to do this. A signal-dependent pedestal, multiplicative gain noise, signed subtracted data and saturation are outside that proof.

## How a scale follows conditionally

Let $S$ be an additive set of possible nonnegative values of an independently defined preparation size $A$, such as action for a fixed normalized waveform. Include zero and use a single response law for each size. Require

1. Pooling distinguishable, independent preparations at $A,B$ has the same total law as preparation at $A+B$.
2. At real depths $u$ in an open interval, increasing size never increases the average $e^{-u X}$.

These are strong, testable premises. One must establish that the pooled and single preparations really are interchangeable. Sending two coherent fields to interfere is a different operation. Compare with the ordering and pooling in [35Q](../OutcomeGeometry/quiet-proof.md).

Fix a reference size $A_*>0$. At fixed $u$ the function $-\log F_A(u)$ is additive and monotone. Bracket $n A$ by adjacent integer multiples of $A_*$ and let $n$ grow. This gives

$$
F_A(u)=F_*(u)^{A/A_*}.
$$

To avoid choosing a complex branch, differentiate on the real interval and continue the identity

$$
F'_A F_*=(A/A_*) F_A F'_* .
$$

At any zero the orders of vanishing obey $m_A=(A/A_*)m_*$ by comparing leading terms. Each transform is strictly positive on the positive real axis and so is not identically zero. In particular zeros coincide there in the complex half-plane for all positive sizes in the sense that their locations agree. This multiplicity obstruction is [prior mathematics](pulsezeros-protocol.md), used also for a bounded transform in [35R](../OutcomeGeometry/retap-proof.md).

Consequently if the reference winds **once**, $A/A_*$ must be an integer. Since all multiples exist by pooling, $S=A_*\mathbb N_0$. This also identifies the entire energy distribution at each multiple by uniqueness of Laplace transforms. More generally a measured turn $m>0$ forces $m A/A_*$ to be integral. A positive winding contradicts the premise that the same family of independent, interchangeable pulses exists at every continuous amplitude. It does not by itself force nature to discard amplitude rescaling. The pooling rule, ordering, or the proposed family may be wrong.

**Remove ordering.** Take allowed sizes $k+l\sqrt2$ for nonnegative integers $k,l$, with independent copies of the primary distribution for each of the $k$ units and constant readings $\sqrt2\,\mathbb E X$ for each of the $l$ others. The representation is unique, the mean is proportional to size and pooling works. At large depth two of the constant readings have smaller transform than three primary readings despite their smaller total size. There is no common positive spacing. The [order table](pulsezeros-order.csv) checks this failure.

## What the geometry of time contributes

Use a wave whose normalized action spectrum is $\mu(d\omega)$, formed by weighting its traveling-wave energy spectrum by $1/\omega$ and normalizing. For the harmonic continuation of the integrated field, each positive-frequency amplitude at depth $d$ is multiplied by $e^{-\omega d}$. This is the [minimum Dirichlet extension](../OutcomeGeometry/delays-proof.md). The normalized complex overlap with a copy translated by time $\tau$ and continued at the same depth is, with normalization by the **original** squared norm,

$$
\int e^{-(2d+i\tau)\omega}\,\mu(d\omega).
$$

Here use the positive-frequency inner product, which keeps the phase, and $d,\tau$ in seconds. With $\omega_*$ a calibrated frequency, set $u=2d\omega_*$ and $v=\tau\omega_*$. This equals the measured transform **if** the law of $X$ is the law of $\omega/\omega_*$ under $\mu$. Standard optics gives just that for an ideal one-photon wave packet with frequency probability $\mu$, energy $E=\hbar\omega$, and $E_*=\hbar\omega_*$. The equality is an extra preparation and readout bridge. Harmonic minimization alone determines a wave overlap. It does not identify it with a calorimeter histogram.

A coherent state with mean one photon in the same shape instead has transform $\exp(F-1)$ by the Poisson sum. At arbitrary mean $q$ it is $\exp(q(F-1))$, respects pooling and ordering for every real $q\ge0$ and never vanishes. Its mean energy scales continuously. An ordinary deterministic classical wave also gives a zero-free transform. Classical random energies can reproduce the first example too. The turn is sensitive to how the pulse was prepared, even when mean energy and spectral shape agree.

## Example and bounded finite test

Take $X=1/8+J+Y$ with $\Pr(J=1)=0.8,\ \Pr(J=0)=0.2$, and an independent exponential $Y$ of mean 0.04. This is a continuous spectrum with overlapping tails. Its transform

$$
F(z)=e^{-z/8}\frac{0.2+0.8 e^{-z}}{1+0.04z}
$$

has a simple zero at $\log4+i\pi$. Use the inscribed regular 64-gon of radius 1 about this point. The independent blank has exponential mean 0.03. Both measurements use 100,000 independent launches. Keep misses and empty launches in the definition of the record. The control choice and polygon must be fixed independently of these trials.

For $M$ vertices and $n$ samples in each run, with total statistical error probability $\delta$, use

$$
r=2\sqrt{\log(8M/\delta)/n}.
$$

Each real coordinate is in $[-1,1]$. Apply the two-sided Hoeffding bound at $r/\sqrt 2$ to each coordinate of both experiments and union bound. No independence across vertices is used. Allow additional complex bias $b$ at each vertex. For instance a calibrated absolute energy error $d_X$ contributes at most $|z|d_X$ on a nonnegative record. A corrupted fraction $p$ of readings costs at most $2p$. One needs an upper guarantee for these errors, including overloads and blank drift.

Let $h$ be the minimum real part and $l$ the longest polygon edge. The bound $\sup |F''|\le4/(\mathrm e^2h^2)$ along the edges follows by maximizing $X^2 e^{-hX}$. The linear interpolation error is at most $l^2/(2\mathrm e^2 h^2)$ by the second-derivative remainder, also for complex values by the integral kernel. Compute the minimum distance of each **image segment** to the origin. If both empirical image polygons stay farther away than

$$
r+b+l^2/(2\mathrm e^2 h^2),
$$

straight-line interpolation from measured to true image avoids zero throughout. The two windings and their difference are then certified at joint confidence $1-\delta$, conditional on bias control. Otherwise abstain. For the primary design reject identical subdivision into any number of parts greater than one only on a certified difference of one. A measured null on one contour does not prove divisibility.

## Reproduction and outcome

Run `python3 -B LocalExchange/pulsezeros.py` with seed 8322 and the [recorded environment](README.md#replay). At $\delta=0.01,b=0.005$, the statistical and mesh terms are 0.02083 and 0.00437. The simulated full and blank margins are 0.07960 and 0.92924. This clears the 0.03020 budget with turns 1 and 0. The program compares polygon angles to signed crossings, integrates the logarithmic derivative on the edges, and checks a quadrature over the spectrum and a separate Poisson sum. Deterministic errors are below $10^{-8}$ by order 12. The [sample-size series](pulsezeros-sizes.csv) reuses prefixes only to show convergence.

* Two identical pulses turn twice but the empirical margin 0.00689 fails the design tolerance. Broad exponential offsets also leave the turn intact analytically while defeating certification.
* A zero belonging entirely to the background gives turns one and one, so the difference is zero. Clipping at 0.6 can erase the primary turn. A missing photon with probability 0.35 also eliminates it on this contour. The reversed band weights have no enclosed zero.
* These controls are exploratory. The method tests a single preparation for failure of independent subdivision. It cannot demonstrate pooling or ordering for untested sizes. It does not fix a common dimensional constant across different pulse shapes and makes no departure from quantum mechanics.
