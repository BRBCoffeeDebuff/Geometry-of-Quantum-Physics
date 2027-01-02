# 70H · The shortest wait to a change of state

[Index](README.md) · [Prior work and test design](fastlight-protocol.md) · [Program](fastlight.py) · [Data](fastlight-data.csv) · [Grid](fastlight-grid.csv) · [Controls](fastlight-controls.csv) · [Random laws](fastlight-random.csv) · [Trials](fastlight-trials.csv) · [Replay](README.md#replay)

**How soon can a wave look different?** Compare two copies separated in time, asking how much of the delayed copy still matches the original. Suppose the spatial colors of the wave are fixed, all directions behave alike, and differences of frequencies have a speed limit set outside the calculation. For short delays the fastest loss of match occurs when each step in radial wave number uses the entire speed allowance in the same direction. That gives the familiar linear dispersion of light, up to a carrier and a choice of sign.

The minimum here is the waiting time to a given change of state. A photon travelling a shorter route in physical space would be a different claim. A wave on one shell can travel while this particular clock never changes.

![Three laws compared before phase wrapping, followed by two speeds whose ordering reverses at long times](fastlight.png)

## Minimum time at fixed spatial spectrum

Use [70G](roundwave.md) in spatial dimension at least two. Let $R=|k|$ after subtracting the mean wave vector. Set $X=cR,Y=\omega$, both angular frequencies. Assume $c>0$ is independently calibrated. In the Fourier support of the space and time match K require
$$
|\Delta\omega|\le c|\Delta k|.
$$
The support is that of the differences of two independent draws from the compact spectral law. Every difference of support points belongs to it by continuity. Joint isotropy lets us place any two supported wave vectors in the same direction without changing their frequencies. Thus $|Y-Y'|\le |X-X'|$ on all pairs. Conversely the latter implies the support condition by the reverse triangle inequality. In particular Y is a single valued function of R, even on a disconnected support. This beat constraint needs a physical test. It does not follow from a statement about causal fronts.

Write $L=\max X-\min X$. If $L=0$ the match is always one. Otherwise at **any single** delay $0<\tau\le\pi/L$,
$$
K(0,\tau)=E\cos(\tau(Y-Y'))\ge E\cos(\tau(X-X'))=K_*(\tau).
$$
Cosine decreases strictly from zero to $\pi$ in its argument. Equality forces every pair distance to agree, first almost surely and then on the support. The two endpoints must be L apart in Y, so distances to the endpoints put every intermediate point on the same line $Y=b\pm X$. Both signs attain equality. The extremal match decreases strictly on the whole interval. Hence the first possible time to reach a prescribed ray angle $\arccos\sqrt K$ in its range, above zero, is the extremal time, with the same equality condition. No guess about a shortest path in spacetime entered.

Remove b and the spatial carrier. Each occupied plane wave then solves $\partial_t^2u=c^2\nabla^2u$, as does their superposition. The conventional calculation starts from this scalar equation and substitutes a plane wave in one line. Our argument has content in the reverse direction if the speed cap and fastest change can be justified independently. It does not select the propagation sign. Radial symmetry makes the two amplitudes conjugates up to carriers. Maxwell polarization, causal preparation, and the value of c are still separate inputs.

## How close to linear?

Write $V=\operatorname{Var}X,W=\operatorname{Var}Y,C=\operatorname{Cov}(X,Y),D=V-W$, $\epsilon=K-K_*$. The derivative of $1-\cos(\tau\sqrt z)$ is $\tfrac12\tau^2\operatorname{sinc}(\tau\sqrt z)$ with $\operatorname{sinc}u=\sin u/u$. Integrate between the squared frequency differences and use $E[(X-X')^2]=2V$. Then
$$
\tau^2\operatorname{sinc}(\tau L)D\le\epsilon\le\tau^2D.
$$
Use an interior delay for a positive lower coefficient. The minimum mean squared residual allowing either sign and any intercept is $B=V+W-2|C|$. We obtain
$$
 B\le \min\{L\sqrt D,\ L^2D/V\}.
$$
Indeed $A=(X-X')^2-(Y-Y')^2$ lies between 0 and $L^2$, so $EA^2\le 2L^2D$. Centering in each independent argument is an orthogonal projection in the space of square integrable functions. It leaves $-2[(X-EX)(X'-EX)-(Y-EY)(Y'-EY)]$, whose squared norm is $4(V^2+W^2-2C^2)$. Therefore
$$
B(V+W+2|C|)=(V+W)^2-4C^2\le2(V^2+W^2-2C^2)\le L^2D.
$$
The second factor is at least both V and B. This estimate presumes exact cap, isotropy and radial calibration. It controls spectral weight, with no uniform guarantee on a faint mode.

## Where the picture fails

* At time $2\pi$ two equally weighted frequencies separated by one give match one. Half the gap gives zero. Phase wrapping reverses the comparison.
* With c one, the same round spatial marginal but $Y=k_z$ obeys the beat cap. In the three-shell example below its match is .38244, below .72855. The joint law has a preferred direction.
* Without the cap take one radius with equal frequencies $+1,-1$ in weight, independent of direction. The temporal match falls to one half by $\pi/4$ despite zero radial spread. Under the cap a folded law $Y=|X-2|$ uses full speed on each segment yet loses change across the fold.

## Test and decision

For shell radii 1,2,3 and weights .25,.50,.25 at $c=1,\tau=\pi/4$, the match is .728553 for the straight law and .890165 for frequencies 1,2,2. A filter projecting back onto the preparation, with a calibrated binary readout of gain .8 and absolute error at most .006, has worst rates .588843 and .706132. Count all launches. At least 1,040 matches in 1,600 independent trials rejects the straight law. The predeclared exact binomial false alarm and miss risks for this comparison are $3.04\times10^{-7}$ and $5.39\times10^{-7}$. Independently verify timing, shell weights, angular symmetry, filter loss and background. One test cannot certify a support condition.

[Simulation](fastlight.py) with seed 70008 compares a matrix exponential, a phasor sum and pair differences. It checks 1,500 random spectra including folds, refines radial and angular quadratures separately (final angular amplitude error below $10^{-14}$), and checks the directional and counting simulations within five standard errors. Other examples are diagnostics. No experimental data. The classical wave projection and quantum single-excitation overlap agree given the same readout law. No individual outcome or unit of action follows.
