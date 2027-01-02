# 86Y · Every consecutive split can pass

[Index](README.md) · [Prior work and test design](allthepairs-protocol.md) · [Program](allthepairs.py) · [Data](allthepairs-data.csv) · [Triples](allthepairs-trials.csv) · [Power](allthepairs-power.csv) · [Curves](allthepairs-curves.csv) · [Replay](README.md#replay)

Every neighboring pair of readings can look like two fresh draws, for **every choice of the two gain settings**, while the first and third fair readings agree just **25%** of the time. Fresh fair labels agree 50% of the time. This gives a simple counterexample to an attractive test of independence.

![At the left all consecutive comparisons coincide. At the right different updates give different rates of agreement two steps apart.](allthepairs.png)

Picture a random point on a sphere. A reading asks whether the point is below a selected height. Turn the sphere about a fixed horizontal axis, always in the same sense. Choose the angle by drawing its cosine uniformly from −1 to 1. The first turn hides all information about the old height from the new height. The **direction** of the turn still matters at the following step.

## What all consecutive readings can establish

Use the [86X](keeptheresidual.md) convention. The current direction $X$ is uniform. The independent rotation $R$ in a gap is unaffected by the labels and the gains. The reading at gain $p$ is the indicator of $e\cdot X\le 2p-1$, with $e$ the north pole. Each reading leaves the state unchanged.

**Claim.** The answers at any consecutive pair of prescribed gains $p,q$ have joint first-label probability $pq$ for all $p,q$ if and only if $c=e\cdot Re$ is uniform on $[-1,1]$. No inverse symmetry is required.

**Proof.** The complete set of cuts determines the joint distribution of the two heights. If independent, even conditioning on the first height within $\epsilon$ of the north pole leaves the second height uniform. The point is then within $\sqrt{2\epsilon}$ of $e$ and the second height differs from $c$ by at most this amount. Rotation independence keeps the law of $c$ unchanged by the conditioning. Take the limit.

Conversely, given the first height $s$, its azimuth is uniform and independent of $R$. Thus the next height has the law of
$$
sc+\sqrt{1-s^2}\sqrt{1-c^2}\cos\Phi
$$
for independent uniform azimuth $\Phi$. With uniform $c$ this is a projection of a uniform direction along a fixed axis, hence uniform for every $s$. This elementary argument is consistent with the [classical spherical product identities](allthepairs-protocol.md). It excludes every finite rotation menu for **exact agreement at every consecutive gain pair**.

## One calculation that breaks the inference

Take $R=R_y(\theta)$ with density $\sin\theta/2$ on $[0,\pi]$. This gives precisely the required cosine law. At equal gains the two-step rotation through $\theta_1+\theta_2$ gives hemisphere agreement $|\,\theta_1+\theta_2-\pi\,|/\pi$ by the wedge calculation of [86X](keeptheresidual.md). Reflection of the second angle has the same distribution. With $F(t)=(1-\cos t)/2$,

$$
P(\mathrm{match})=\frac{\mathbb E|\theta_1-\theta_2|}{\pi}
=\frac2\pi\int_0^\pi F(t)(1-F(t))\,dt=\frac14 .
$$

The integral counts thresholds lying between two independent angles, in either order. This is a stationary process. Its direction of motion breaks transition reversibility. Uniform angle instead of uniform cosine generally loses the consecutive agreement property.

## A sufficient check with reversibility

With a fresh fair random sign on $\theta$, reversibility returns. The projected normals are now antipodally symmetric. The fair-label stream is independent because from any state off a null set the conditional next probability is $1/2$. Other gains expose memory. At $p=.70$, the probability of passing the cut given the current state is one on an open patch near the normal to the rotation plane and is lower elsewhere. By [86X](keeptheresidual.md) the two-step covariance is positive.

More generally, with a reversible update, zero two-step covariance at **every common cut** makes each next-cut probability a constant given the full state. Intersect the full-measure sets for rational cuts and use right continuity. The conditional next height is uniform for almost every current state. The Markov property then gives independent uniform heights for any finite sequence. Equivalently, $R^\mathsf{T}e$ must be uniform on the sphere. Indeed its projections onto almost every direction are uniform, hence all by continuity of their characteristic functions, which determine its law. A uniform azimuth before the meridian rotation supplies this condition directly. This sufficient randomization requires an appropriate continuous input or an equivalent physical mechanism.

## Reproducible comparison

[Direct Jones propagation](allthepairs-data.csv) tests 49 adjacent gain pairs per model using 160,000 independent triples per model. The four uniform-cosine or fresh cases pass a joint 99% two-sided Hoeffding check over 196 comparisons. These reuses of the same trajectories are dependent. The union bound does not require independence among comparisons. [Curves](allthepairs-curves.csv) and the flat-angle control are diagnostic. Nested adaptive integration of the hemisphere formula agrees with $1/4$ to $10^{-9}$. Run **python3 -B allthepairs.py**, seed 8625.

In a programmable analogue use independent stationary starts per triple, two fresh commands, a nondisturbing normalized power read after each step and a fixed cut at one half. Preserve timestamps, missed triggers, ambiguous labels and all third readings. For a conservative rejection of fresh fair draws, count any incomplete triple as a possible match. Bound total bias on the scored probability by .01 independently, including any missed-event penalty for the power calculation. Check detector recovery, storage, source reset and the cosine distribution. In 2,000 independent triples reject the fresh prediction if the match fraction is below $.5-.01-\sqrt{\log(100)/4000}=.45607$ using the unrounded expression. The [simulation](allthepairs-trials.csv) gives .2365 for one sense and .509 for fresh draws. [Power](allthepairs-power.csv) is at least .99 already by 200 triples at level .01 under these assumptions.

Independent ideal photon preparations give independent labels. Ordinary stored coherent waves with the same rotations give the calculated dependence. No conversion from a passive sweep deposit to a photon report is assumed.

**Decision.** Testing all neighboring gain pairs identifies the distribution of one cosine. It cannot establish a reset. Without reversibility, ask whether testing **all** pair separations can still miss higher correlations.
