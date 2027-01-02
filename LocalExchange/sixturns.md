# 86T · Six private turns of a polarization

[Index](README.md) · [Prior work and test design](sixturns-protocol.md) · [Program](sixturns.py) · [Data](sixturns-data.csv) · [Counts](sixturns-gates.csv) · [Bounds](sixturns-trials.csv) · [Harmonics](sixturns-spectrum.csv) · [Replay](README.md#replay)

A hand moving on a circle can hide a fast repeating pattern from any finite list of turns. Give it a second angular coordinate and the conclusion can change. Let the shared information be a direction on a sphere. Choose a private rotation about one of three perpendicular axes, forward or backward through about $126.87^\circ$. With the precise rotations below, **no pattern of accepting patches, however fine, can keep the two answers perfectly opposed** at high efficiency.

At 47.5% firing probability per side, at least **3.975%** of all trials must give two reports. That figure is a lower bound. The exact best binary response remains unknown here. Ordinary one-photon counting at this efficiency gives zero in the absence of background or pairs.

![A bound that includes every angular resolution and its consequence at different efficiencies](sixturns.png)

The sphere is the Poincaré sphere of pure polarizations. Its poles can represent right and left circular polarization. The equator then represents linear polarizations. It describes a wave's internal state. It does not locate the detector in space or add a time direction.

## A precise replacement for the clock

Fix the mode, intensity, time window and split. Let $X$ be uniform on the sphere. Shared information reaches B solely through $Y=RX$, with $R$ a private equiprobable choice from

$$
R_x(\pm\theta),\ R_y(\pm\theta),\ R_z(\pm\theta),\qquad
\cos\theta=-3/5,\quad\sin\theta=4/5 .
$$

Here $\theta$ is the positive angle. A can have arbitrary information about $X$ but has no access to the private command. B has no access to the command or shared context apart from $Y$. Its remaining randomness is private. Define $f(x)$ to be A's conditional reporting probability and $g(y)$ B's probability. No conditions of smoothness or monotonicity. Let $A,B,C$ denote the two marginals and joint rate on the complete set of triggers.

With normalized spherical area, define $Tg(x)=\mathbb E_R g(Rx)$. Rotation invariance gives $\int f=A,\int g=B$. The [Lubotzky–Phillips–Sarnak bound, Eq. (1.2) and example](https://ma.huji.ac.il/~alexlub/PAPERS/Hecke%20Operators%20and%20Distributing%20Points%20on%20S2%20II.pdf#page=1) is $2\sqrt5$ on the nonconstant harmonics for the **sum** of these six rotations. The average therefore has norm at most $\rho=\sqrt5/3$ there. This deep result is established prior work. Applying Cauchy–Schwarz,

$$
|C-AB|=|\langle f-A,T(g-B)\rangle|
\le \rho\sqrt{A(1-A)B(1-B)},
$$

since $f^2\le f$ and $g^2\le g$. Combine with $C\ge\max(0,A+B-1)$. This also proves a bound with $\rho^k$ after $k$ successive independent choices if only the final polarization reaches B. It applies to arbitrary private local response including thresholds. At $.475$ per end the lower limits are .039752 after one step and .087083 after two. At .80 efficiency the one-step bound is zero, the two-step bound .02667. With a 70/30 split at .95 efficiency, one step gives .03072.

## How to realize and check the comparison

In a consistent basis the Jones commands are $(I\mp2i\sigma_j)/\sqrt5$ for the three Pauli matrices. They implement the stated rotations on normalized Stokes vectors. The global optical phase is assumed inaccessible to this receiver. Select the command after splitting. Use equal transmission and delay, isolate the drive and keep both local time records and every blank. Verify polarization independence of detection and test for electrical or spectral tags. Use a known vacuum input on the spare port and independently prepared polarization directions. Uniformity of the full input law, including any unresolved structure, is a strong model premise.

A conventional direct, polarization-insensitive counter commutes with these lossless rotations. A single incident photon has the same probability of reaching each detector as before, and cannot reach both. The [one-plus-pair and background benchmark](shakethehand.md) gives .0005462 doubles with in-gate efficiency .95. Independent ordinary Poisson detection gives $AB$. The fourth record, neither, always equals $1-A-B+C$.

For the primary 30,000 independent gates, form one-sided exact binomial limits at .01/3 each, lower for A and B and upper for C, widened by .001 per field. With exact rotations, allow a further .005 total variation in their probabilities. This changes $C$ by at most .005 and leaves the marginals fixed. Use the conservative floor $A_LB_L-\rho/4-.005$, with lower inputs capped at .50. Reject only if it exceeds the upper double limit. In the [simulation](sixturns-trials.csv) there were 12 doubles. The floor was .02673 and the upper limit .00183. Even 10,000 gates suffice for 99% power under the assumed benchmark by adverse .01/3 binomial quantiles including the bias, while 5,000 give no such guarantee.

## Ways it fails

1. A single rotation axis leaves its axial coordinate invariant. Even uniform choice among identity and three half turns about the axes has **zero mean rotation matrix** but preserves $|X_z|$. This last quantity is uniform on $[0,1]$. Let A accept below .475, B above .525. Perfect exclusion survives. A shared pulse parameter bypassing the rotation can do the same.
2. Replace the uniform sphere by 40 equally likely generic prepared directions. Their six images per direction almost surely do not intersect the images of any other direction. B can decode the original index and the two ends can use disjoint lists of 19. The sampled constellation had minimum cross-direction chord distance .00347. A large finite list alone is no substitute for the assumed law.
3. An angular tolerance on a command is different from uncertainty in its selection probability. Even a tiny rotation can move a high azimuthal harmonic almost to its negative. Thus a small-angle perturbation argument in unrestricted operator norm fails. This observation alone does not prove the six-rotation gap is unstable. No angle-tolerance guarantee is claimed here.

Run **python3 -B sixturns.py** in a disposable copy, seed 8620. Jones propagation agrees with three-dimensional rotations on 512 random spinors to $10^{-9}$. [Harmonic blocks](sixturns-spectrum.csv) use angular momentum matrices and $\sum_j\cos(\theta J_j)/3$ for degrees 1–24, 29 and 32. The first block equals $-I/15$ directly. These numerical checks cannot prove an infinite-degree claim. [Direct draws](sixturns-gates.csv) use 300,000 gates per example with deterministic and smooth probabilities including a pattern with 1,009 repetitions. The [analytic table](sixturns-data.csv) distinguishes repetitions of the response pattern from successive independent rotations.

**Decision.** Changing the group of allowed motions has a real mathematical consequence for this proposed classical mechanism. Its physical scope is still limited. A complex two-component wave contains an overall phase that the polarization sphere discards. Test whether keeping it restores the escape route.
