# 70E · One moving reference can impose a common clock

[Index](README.md) · [Prior work and test design](onehistory-protocol.md) · [Program](onehistory.py) · [Data](onehistory-data.csv) · [Controls](onehistory-controls.csv) · [Aliasing](onehistory-alias.csv) · [Resolution](onehistory-resolution.csv) · [Weak mode](onehistory-weak.csv) · [Trials](onehistory-trials.csv) · [Replay](README.md#replay)

**One reference can constrain a whole family of clocks even when it cannot identify the states.** Run the reference through every delay. Suppose the matching pattern with any other preparation stays fixed as both start times advance. If the reference itself has a steady finite-dimensional motion and spans every mode being tested, then every continuous pure preparation must follow the same motion.

How can a filter that sometimes confuses two states still do this? Think of seeing a point on a sphere from directly above. You might not know if it is on the upper or lower half. But it cannot move from one to the other continuously while its exact projected position stays fixed. The same argument works with many more than two possibilities.

![A smooth switch is visible between equal endpoints. An instantaneous jump escapes the comparison. Weak reference content can hide an entire change of state](onehistory.png)

## The rule

Assume a continuous pure reference with the [finite-rank stationary matches of 70C](clocklift.md). Choose its time origin and a basis of its vector span so it has one component per distinct frequency,
$$
r(s)=\sum_{j=1}^d \sqrt{p_j}\,e^{-i\omega_j s} e_j,\qquad p_j>0,\quad\sum p_j=1.
$$
This is possible even for a degenerate generator because the orbit uses one vector in each occupied eigenspace. Let $x(t)$ be **any continuous ray in that span**. Require only that
$$
|\langle r(t+\tau),x(t)\rangle|^2
$$
be independent of t whenever the times are in the common open interval, for every delay $\tau$. Then $x(t)$ is the ray of $U(t)x_*$ with $U(t)e_j=e^{-i\omega_j t}e_j$. No self comparisons of x, cross checks between different x histories, or loop measurements are required. Apply separately to any number of histories. The [three clocks](sharedtime.md) evade this because each visits only two of the three modes.

## Proof

Remove the known reference motion by $y(t)=U(-t)x(t)$. Locally choose unit representatives. Define $b_j(t)=\sqrt{p_j}\,y_j(t)$. The squared modulus
$$
\left|\sum_j b_j(t)e^{i\omega_j\tau}\right|^2
$$
is stationary. For any two start times, there is a shared open interval of delays near zero. Independence of distinct exponentials therefore fixes every autocorrelation sum $\sum_{\omega_j-\omega_k=g} b_j\bar b_k$, including those with repeated gaps. It suffices to show that this leaves only finitely many choices of ray.

Choose a rational basis of the finite list of real frequencies and clear denominators so each frequency has an integer coordinate vector. Replace these by integer labels $n_j$ using a linear functional on the vectors. It can be chosen to distinguish every distinct difference on the finite list. For instance use successive powers of an integer outside the finite zero sets of the nonzero difference-of-differences polynomials. Shift all labels to start at zero. The autocorrelation sums have exactly the same groupings. This relabeling is for the proof only.

Put $F(z)=\sum b_j z^{n_j}$, $N=\max n_j$. The nonzero polynomial
$$
F(z)\,z^N\overline{F(1/\bar z)}
$$
is now fixed. A divisor of this polynomial has just finitely many choices up to scaling, including zeros and shifts. Its modulus on the unit circle fixes the scale up to phase. This is the familiar [finite spectral factor ambiguity](onehistory-protocol.md). All $p_j$ are positive, so each choice determines at most one ray y. The continuous image of a connected interval in a finite set is one point. This proves the claim. The actual reference trajectory matters. Its self-distance data alone may admit [different spectra](angles.md).

## How many comparisons?

If the reference gaps are known there are $D=\#\{\omega_j-\omega_k\}$ distinct signed gaps including zero. On a common observation window, D equally spaced delays suffice if $e^{igh}$ are distinct for the chosen step h. The matrix of exponential samples is Vandermonde, so the samples fix all gap sums. This is sufficient, with no claim of minimality. One still needs stationarity throughout the start-time interval. Testing finitely many starts requires a separate regularity or sampling assumption. An aliased grid can lose information. Three delays $0,\pi,2\pi$ miss the distinction between $(1,i)$ and $(1,-i)$ after normalization at unit gap, while $\pi/2$ separates them.

**Two modes give a direct resolution estimate.** With equal reference weights, the delay scan reads $(1+r_x\cos\tau-r_y\sin\tau)/2$ for the Bloch vector r of the co-moving ray at unit gap. Suppose at every start all these readings differ from the initial ones by at most $\epsilon$. The transverse projection moves at most $2\epsilon$. The pure trace distance is half the Euclidean Bloch distance. For two points on the same closed hemisphere the squared vertical difference is at most the difference in squared transverse radii in absolute value, hence at most $4\epsilon$. This gives distance at most $\sqrt{\epsilon+\epsilon^2}$. For opposite hemispheres pass through an equator point u. Each squared Euclidean chord to u is twice one minus the transverse dot product with u, at most twice the transverse distance to u. Those distances are bounded by $2\epsilon$ and $4\epsilon$. Thus for $0\le\epsilon\le1$ the overall trace distance is at most
$$
\min\{1,(1+\sqrt2)\sqrt\epsilon\}.
$$
The square-root dependence is necessary. Move the co-moving real vector $(\cos\theta,\sin\theta)$ continuously from $\theta=\pi/4-\beta$ to $\pi/4+\beta$ along the short arc, with $0<\beta<\pi/4$. The maximum discrepancy is $\sin^2\beta$ while the end distance is $\sin 2\beta$. This bound does not rely on a minimum speed.

## What breaks

* Jump directly between those endpoints and the full scan is unchanged. A continuous *mixed* diagonal state can also change populations without changing any equal-weight reference reading.
* Omit a mode. For $r(t)=(1,e^{-it},0)/\sqrt2$, the candidate $(1,e^{-it},e^{-7it^2})/\sqrt3$ has stationary cross matches and nonstationary self matches. No common fixed law exists.
* Even without an exact omission, vary the relative phase of an equal superposition by $\pi$ in the moving frame. At reference weights p and $1-p$ the states become orthogonal while the largest reading change is only $2\sqrt{p(1-p)}$. Thus the exact theorem alone supplies no useful error bar without mode calibration.

## Tests and implications

[Independent check](onehistory.py) uses seed 70005. Five spectra with 100 random vectors each, including irrational spacings and repeated gaps, reconstruct 301 held-out delays to $1.5\times10^{-12}$. Coefficient sums and lab-frame amplitudes are computed independently. Condition numbers up to 93 already warn about noise. [Controls](onehistory-controls.csv) and [resolution](onehistory-resolution.csv) retain the failures.

The [registered check](onehistory-protocol.md) uses $\beta=\pi/6$. Match probability is .75 at both endpoints and one midway. Randomize between start and midpoint. Score a midpoint match or any start nonmatch. With constant .8 efficiency this gives .60 instead of .50. Keep absences. Check brightness and mode populations separately, delay, analyzer leakage and detector recovery on interleaved controls. Allow .005 absolute bias. At 1,100 or more scores in 2,000 independent launches reject constancy. [Exact risks](onehistory-trials.csv) are below .000031 and .000021. Fifty thousand simulated batches check precision. A null result at two times cannot certify a common motion.

**Decision.** A single spanning reference removes the cycle problem without demanding that all probes be tomographically complete. Standard evolution predicts stationarity by cancellation. The reverse argument uses the same pure-state metric, adds continuity and a calibrated span, and drops an independent dynamical assumption for each other preparation. The fixed frequencies still need physical units and an origin.
