# 62J · What the escaping wave remembers

[Index](README.md) · [Prior work and test design](release-protocol.md) · [Program](release.py) · [Data](release-data.csv) · [Checks](release-tests.csv) · [Probes](release-probes.csv) · [Refinement](release-steps.csv) · [Replay](README.md#replay)

Imagine a source that has gone quiet. A collector covering the entire outgoing wave can still tell what range of energies was present at launch. A probe that watches just the first few sites can see almost nothing. And a separate memory bit could still read “yes”. These statements concern three different readings.

The limiting spectral identity is [known in decay theory](release-protocol.md). Here is a finite check that works before we know whether the source stays empty. Compare the outgoing energy phases with a short reference experiment at the source. The size of any discrepancy is limited by how much returns during a later time window.

![The first three sites empty while the phase of the total outgoing energy approaches the launch reference](release.png)

## Finite comparison

Use [62F](spectrum.md) with a fixed self-adjoint $H$, one unit vector $e$ in its domain, the initial mean subtracted and $\hbar=1$. No sign restriction on $B$. Write
$$
H=\begin{pmatrix}0&g^\dagger\\g&B\end{pmatrix},\quad
\psi_t=e^{-itH}e=(A(t),z_t),\quad P(t)=|A(t)|^2,\quad K=\|g\|.
$$
The spectral law of $H$ in $e$ is $\rho$. The receiver measure $\sigma_t(I)=\langle z_t,1_I(B)z_t\rangle$ counts the **total** receiver energy per launch, including the weight lost by excluding the source. Its mass is $1-P(t)$. For lag $u>0$ define
$$
S_t(u)=\int e^{-iuE}\,d\sigma_t(E),\qquad
\overline P=\frac1u\int_t^{t+u}P(r)\,dr.
$$
Then
$$
\boxed{|S_t(u)-A(u)|\le
\sqrt{P(t)P(t+u)}+Ku\sqrt{(1-P(t))\overline P}.}
$$
Restore units by using $uE/\hbar$ and $Ku/\hbar$. For the proof, take the inner product with $z_t$ in
$$
z_{t+u}=e^{-iuB}z_t-i\int_0^u e^{-i(u-r)B}g A(t+r)\,dr.
$$
Unitarity gives $\langle\psi_t,\psi_{t+u}\rangle=A(u)$. Thus $S_t(u)-A(u)$ equals $-\overline{A(t)}A(t+u)$ plus $i$ times the inner product with the integral. Bound this by Cauchy–Schwarz in space and time. Negative lags follow by conjugating the two transforms. This argument allows unbounded receiver energies since the coupling is bounded.

**Why the interval matters.** A resonant pair with $K=1$ has $A(t)=\cos t$ and $B=0$. At $t=\pi/2$ the source is exactly empty and $S_t(2)=1$ even though $A(2)=-0.4161$. The coupling can refill the source during the comparison. One perfect swap does not establish permanent escape.

## What follows if $P(t)\to0$

1. For every fixed lag, $S_t(u)\to A(u)$, the characteristic function of $\rho$ in our sign convention. Normalize by the outgoing mass, which tends to one. The continuity theorem gives weak convergence $\sigma_t\Rightarrow\rho$ without assuming a density. No claim of convergence in total variation is needed.
2. The source law has no atoms by the [random delay argument](trapped.md), since its averaged return tends to zero by dominated convergence. **Even moving energy windows of vanishing width lose all their mass.** Otherwise some sequence would retain a fixed positive mass. Tightness would keep those windows in a bounded region along a subsequence. Extract converging centers, enclose the windows in any fixed closed neighborhood of the limit and apply the closed-set bound for weak convergence. Shrinking that neighborhood gives an atom, a contradiction. The same holds for any fixed finite number of such windows.
3. $\psi_t$ tends weakly to zero. Test first against every time translate of $e$ using $A(t-s)$, then finite combinations and their norm closure. The orthogonal complement gives zero identically. Consequently every compact probe vanishes in expectation by finite-rank approximation. In particular $g^\dagger z_t\to0$.
4. The outgoing first moment goes to zero by conservation of the mean and disappearance of $2\operatorname{Re}(\overline{A(t)}g^\dagger z_t)$. The second moment $\|Bz_t\|^2$ goes to $K^2$ by
$$
K^2=\|H\psi_t\|^2=|g^\dagger z_t|^2+\|Bz_t+gA(t)\|^2.
$$
This also checks the energy budget when arbitrarily large energies are allowed. A vanishing **time average** of return alone does not supply the pointwise hypothesis used here.

A finite-dimensional meter read while ignoring an infinite outgoing system has effects like $|1\rangle\langle1|\otimes I$. This operator has infinite rank and is not compact. A fixed meter energy can coexist with a spread carried elsewhere. The argument rules out concentration of the **whole** outgoing spectral law, with no conclusion about individual meter increments.

## Numbers and proposed test

On the unit half-line chain of [62F](spectrum.md), at $t=20$ the first three receiver sites carry only 0.000371, while all receivers carry 0.999960. At lag 2 the receiver transform is $-0.033036$ versus $-0.033022$ at launch. The discrepancy is 0.0000143 against a bound 0.00885. [Finite chains and continuum quadrature](release-steps.csv) use different descriptions of the outgoing field. The plotted finite chain precedes reflection, and the small staircase error in its cumulative distribution remains a discretization error. [320 dense complex controls](release-tests.csv) at seed 621228 have maximum complex identity defect below $3\times10^{-15}$. Run **python3 -B release.py** here using the [replay environment](README.md#replay).

Use identically prepared copies and a calibrated interferometric reference. Measure both quadratures of the launch overlap after lag $u$ and of the outgoing overlap under the receiver alone for duration $u$, with the latter weighted by departure. A receiver energy measurement with sine and cosine scoring gives the same averages. Include zero on absent receiver trials. Separately estimate return at $t,t+u$ and a time uniform between them. Calibrate energy origin, gain, phase, timing, missing events and coupling independently. The protocol assumes bias at most 0.005 per average and known $Ku$ or its conservative upper limit.

For 10,000 independent launches in each of seven groups, simultaneous half-widths 0.055 on signed readings and 0.030 on probabilities fail with probability at most $14e^{-12.5}$ by Hoeffding plus a union bound, conditional on calibration. Reject the fixed model only if the minimum complex distance between the two confidence rectangles exceeds the upper right side of the box, using upper probability bounds and replacing $1-P(t)$ by one. At the simulated means that upper limit is 0.377. A simpler check rejects a single common receiver energy if the largest possible receiver modulus is below the lower departure probability. The [design values](release-probes.csv) give 0.104 versus 0.970. One lag can reject concentration at a point but cannot identify an entire spectrum. Neither check establishes infinite-time escape. Ordinary quantum or coherent wave propagation gives the same comparisons.
