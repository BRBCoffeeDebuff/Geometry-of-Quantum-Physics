# 86X · A perfectly fair sequence can remember

[Index](README.md) · [Prior work and test design](keeptheresidual-protocol.md) · [Program](keeptheresidual.py) · [Data](keeptheresidual-data.csv) · [Angles](keeptheresidual-angles.csv) · [Records](keeptheresidual-trials.csv) · [Power](keeptheresidual-power.csv) · [Replay](README.md#replay)

Start a three-trial run with a fully mixed wave. Read which side of an equal split wins. Keep the wave, turn it once using a randomly selected [six-turn command](sixturns.md), read it again, turn once more and read a third time. Each label is a perfect fair bit when examined by itself.

**The first and third agree 53.6087% of the time.** Three independent fair bits would give 50%. This difference can be checked without observing the internal wave. It tests a particular way of refreshing it. A physical read that changes the stored wave requires a different calculation.

![The same overall label frequency hides excess agreement when the wave is retained](keeptheresidual.png)

## Why look two steps apart?

Let $X$ be the current uniform polarization direction. For the binary minimum rule set $F_p(X)={\bf1}\{X_z\le 2p-1\}$ since the first share is $(1+X_z)/2$. At the uniform law the boundary has zero probability. Assume a stationary Markov chain, undisturbed reads and the same gain $p$ in all three trials. Each step applies a rotation independently of the input. Its distribution is invariant under inversion, making the chain reversible.

Given the middle state, the first and third states are independent with the **same** conditional law. If $q(x)$ is the probability of the first label after one step from $x$, then $\mathbb E q=p$ and

$$
P(\text{match})=\mathbb E[q^2+(1-q)^2]
=p^2+(1-p)^2+2\operatorname{Var}(q).
$$

This is the [known even-lag covariance identity](keeptheresidual-protocol.md). It works for any binary reading of a reversible stationary chain. In particular, for $K$ equally likely operations, $Kq$ is integer valued for a deterministic label. Write $v=Kp-\lfloor Kp\rfloor$. The excess agreement is at least $2v(1-v)/K^2$, by expanding the nonnegative expectation of $(Kq-\lfloor Kp\rfloor)(Kq-\lfloor Kp\rfloor-1)$. This bound is zero for six commands at $p=1/2$. The actual geometry adds information.

## The finite-rotation exception

For the binary minimum rule, $q$ is a positively weighted sum of indicators of spherical caps of fixed area $p$. For $0<p<1$ and a finite rotation menu, the variance vanishes **only** for hemispheres with equal total weight on each direction and its antipode.

To see this, combine identical cap centers. The boundary of one cap meets every different boundary in at most two points unless the circles coincide. A small open piece free of such intersections therefore separates open sets on which the sum jumps. This precludes constancy almost everywhere. Equal circles with distinct centers require the plane through the origin and opposite normals. Hence $p=1/2$. In that case the jump cancels exactly for equal antipodal weights, which also suffices by complementarity. A fair random choice between identity and exchanging the two amplitudes does this. It gives independent fair labels even though the unordered pair of shares is kept forever. The stronger claim that retaining any wave necessarily reveals memory fails.

## The six-command prediction

At $p=1/2$ two hemispheres with axes having dot product $c$ agree with probability $1-\arccos(c)/\pi$. Project onto the plane of the normals. The azimuth is uniform and the two disagreement wedges each have angle $\arccos(c)$. The two independent commands pointing away from the middle state produce [36 ordered pairs](keeptheresidual-angles.csv), with dot products $-3/5,-7/25,9/25,1$ occurring 16, 4, 8 and 8 times. Thus

$$
P(\text{match})=
1-\frac{16\arccos(-3/5)+4\arccos(-7/25)+8\arccos(9/25)}{36\pi}
=0.5360867881\ldots .
$$

For a fixed gain .70, numerical integration gives .603505 versus .58. If the transition is instead a deterministic quarter turn about a horizontal axis, two steps flip the vertical sign and the fair labels always disagree. Reversibility was essential. Merely having a stationary uniform input does not force a positive excess for arbitrary dynamics.

## Checks and experiment

Run **python3 -B keeptheresidual.py**, seed 8624. [Cap quadrature](keeptheresidual-data.csv) conditions on the first axial coordinate, uniform on $[-1,1]$, and integrates the second azimuthal acceptance. Absolute and relative quadrature targets $10^{-11}$ with breaks at tangencies. The hemisphere formula agrees to $10^{-9}$. [Independent Jones propagation](keeptheresidual-trials.csv) uses 40,000 independently initialized triples for each of 15 checks. The two-step rates pass a simultaneous 99% Hoeffding test. The primary synthetic match rate was .53775, the fresh control .49660. The table includes all eight bit strings.

For an engineered analogue prepare one independent uniform residual per triple. Store the amplitudes, read the minimum without changing the normalized vector, and apply exactly one new equiprobable inverse-symmetric command per gap. A digital implementation can preserve the vector perfectly. In hardware check backaction, detector recovery and afterpulsing, drift, trigger ordering, setting independence and successful initialization. Retain missed events. For the primary rejection, score every incomplete or ambiguous triple as a possible match. Require a separate .005 absolute systematic allowance on the score, including the loss of power from incomplete triples for the power claim.

For 40,000 independent triples reject this retained model if the empirical match frequency plus $.005+\sqrt{\log(100)/(80000)}$ is below .5360868 using the unrounded prediction. The [cutoff](keeptheresidual-power.csv) is about .52350. The level is at most .01 and power at least .99 against fresh independent fair labels under the same error budget. Do not treat overlapping triples as independent. For photon counting, independently prepared photons with independent fully recovered detectors yield independent records. Match scoring with losses would require the actual measured blank and double probabilities. A classical wave computer with the same stored vector and splitter operations reproduces the calculated excess.

**Decision.** Equilibrium solves the one-time distribution problem conditionally. A reset or a physical explanation of independence is still needed. A single fair split can hide a retained state. Determine what independent gain choices can uncover without assuming reversibility.
