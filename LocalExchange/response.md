# 60W · How a classical field can imitate the whole table

[Index](README.md) · [Prior work and test design](response-protocol.md) · [Program](response.py) · [Data](response-data.csv) · [Controls](response-tests.csv) · [Replay](README.md#replay)

The same two counters can tell two very different stories. A linear or saturating counter on a classical wave cannot explain the strong correlations in the [weak example](two-counters.md). Allow a counter whose firing probability rises steeply over part of its range, and a classical wave can match **every cell of all twelve measurements**, even when we retain all silent trials. Halving the power at A after the model has been fitted tells these particular stories apart.

![A half-power filter separates a fitted classical source and the squeezed source](response.png)

The distinction is measurable locally. With the filter, A fires on 3.1105% of pumps in the squeezed model and 1.0701% in the fitted classical model. The marginal at B stays fixed in both. No information has to be transmitted between the two counters during a measurement.

## A geometric inequality without assuming photons

Use $A,B$ for the corresponding and crossed probability sums of [60V](two-counters.md), not for the local singles. Suppose a common source variable specifies arbitrary correlated classical fields of total intensities $I_A,I_B$. Each side has a normalized Stokes vector $r$ with $\sum_i r_i^2\le1$. This follows by writing the positive two-by-two coherence matrix as $I(1+r\cdot\sigma)/2$, where $1$ denotes the identity. Pure two-component waves give equality. A chosen port receives $I(1\pm r_i)/2$. At zero intensity use $r=0$.

A local firing probability $f(x)$ depends only on the incident intensity and shared or local preparation data. Require $0\le f\le1$, monotonic increase in the weak sense, and **nonincreasing $f(x)/x$ for positive $x$**. Concavity with a nonnegative intercept suffices but is unnecessary. Examples include linear response over the working range, clipping and independent Poisson counts with background. Allow different curves on each side and fluctuations on each trial, provided the conditions hold for each conditional curve. Given the preparation and these curves, the two local outcomes factor. The choices are independent of the preparation. Then

$$
\boxed{A\le 2B.}
$$

No photon states or occupation labels enter this inequality. Its violation rules out that whole calibrated classical class. Even so it does not assign a probability to an individual photon number.

### Proof

Fix the hidden data. In one laboratory put $t_i=|r_i|$. Let $u_i,v_i$ be the responses to $I(1+t_i)/2,I(1-t_i)/2$, and define $s_i=u_i+v_i,\ d_i=u_i-v_i$. Use primes for the other side. Aligning all signs can only increase $6(A-2B)$, giving at most

$$
\sum_i(3d_i d'_i-s_i s'_i).
$$

Sort both lists by increasing $t$. This pairing maximizes the expression. Indeed $d$ is nondecreasing and $|\Delta s|\le\Delta d$ for an ordered pair because $u$ increases and $v$ decreases. Removing one inversion gains $3\Delta d\Delta d'-\Delta s\Delta s'\ge0$.

Set $h_i=2u_i/(1+t_i)$. Nonincreasing response per intensity makes $h_i$ nonincreasing and implies $v_i\ge h_i(1-t_i)/2$. This also holds at $t_i=1$ by nonnegativity. Hence $s_i\ge h_i$ and $d_i\le t_i h_i$. If the intensity vanishes, $d_i=0$ directly. The sum is now at most

$$
\sum_i h_i h'_i(3t_i t'_i-1)
\le \left(\sum_i h_i h'_i\right)\left(\sum_i t_i t'_i-1\right)\le0.
$$

The first inequality uses oppositely ordered sequences, or the sum of all pairwise difference products. The second is Cauchy–Schwarz on the two unit balls. Average over the source. Equal aligned pure Stokes vectors and linear responses give equality. In the weak quantum benchmark $A-2B=0.07859$.

## How an increasing gain defeats the inference

First work with the known independent dark probabilities removed from both models. Let $m_A,m_B$ be the optical singles and $p,q$ the corresponding and crossed coincidence probabilities from 60P. Define

$$
\lambda=\frac{2m_A m_B}{p+q},\qquad
v=\sqrt{\frac{p-q}{p+q}},\qquad
H=\frac{1+1/\sqrt3}{2},\quad L=1-H .
$$

On fraction $\lambda$ of pumps send a unit classical wave to each lab. Choose the Stokes vector uniformly among the eight corners $(\pm1,\pm1,\pm1)/\sqrt3$ of a cube and send its conjugate to the second lab. Send zero otherwise. With conjugate analyzers every tested port sees either $H$ or $L$ on a lit pulse. In each lab $j$ choose

$$
f_j(x)=\min(1,K_j x^\nu),\quad
\nu=\frac{\log[(1+v)/(1-v)]}{\log(H/L)},\quad
K_j=\frac{m_j(1+v)}{\lambda H^\nu}.
$$

This construction requires probabilities within range. Here $\lambda=0.13749$, $\nu=2.50419$, $K_A=1.52904$, $K_B=1.43889$ with no clipping at either test intensity. On lit pumps the probabilities are $m_j(1\pm v)/\lambda$. Their products average to $m_A m_B(1\pm v^2)/\lambda$ per scheduled pump, giving exactly $p,q$. The means give the two singles. These three numbers fix all four cells. Restore each independent dark event by mapping $f$ to $d+(1-d)f$ in both models. Thus the full records still agree.

Four fitted real quantities describe the imitation, plus an assumed common source geometry. This construction deliberately abandons the nonincreasing gain condition. It addresses the twelve specified settings only. It neither imitates arbitrary Bell experiments nor contradicts the trusted counter results.

## Hold-out and controls

The [program](response.py) projects explicit two-component complex vectors, independently averages over all eight corners, and checks all four cells at all twelve full-power settings to $10^{-10}$. [Controls](response-tests.csv) include random mixtures of intensities and directions, a nonconcave response with log slope increasing from 0.3 to 0.94, Poisson and clipped responses, linear saturation of the inequality and vacuum. Seed 13076. The superlinear and repeated-axis controls deliberately violate the ceiling. The 101 filter values are predictions, not repeated observations.

For a single prespecified comparison insert a calibrated 50% intensity filter at A before its analyzer on 100,000 fresh independent pumps. Hold the source law and all response parameters fixed. The squeezed marginal is $1-(1-x)/(1+\mu a/2)$ and the classical one is $x+(1-x)m_A 2^{-\nu}$, where $x$ is the A dark probability. Reject the specified steep model above 0.02090 and the specified squeezed benchmark below it. Each directed sampling error is below $10^{-7}$ by Hoeffding given a total absolute bias budget of 0.001 including fit uncertainty, filter error, source drift, missing records, dead time and dark changes. Interleave independent full-power controls, check transmission in both modes, measure dark gates and scan calibrated local probes over the whole intensity range. Failure to bound drift or fit error invalidates this precision claim.

The test discriminates **these fitted models**. A different monotone response can change its intermediate values while agreeing at the endpoints. The geometry of the measured boundary field alone leaves the instrument law open.
