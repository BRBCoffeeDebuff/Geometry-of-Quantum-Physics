# 60Z · A gate that remembers a dark instant

[Index](README.md) · [Prior work and test design](profiles-protocol.md) · [Program](profiles.py) · [Data](profiles-data.csv) · [Checks](profiles-tests.csv) · [Replay](README.md#replay)

What if a detector remembers **when** the light was present? An integrating detector responds to the total. A peak detector responds to the largest surge. Both still satisfy the [three-rate inequality](angles-filter.md) even if polarization changes throughout the pulse. A receiver that requires light in **each** of three intervals defeats it.

In fact one such receiver with a specially prepared classical wave can reproduce all the quantum probabilities at all uniform filter settings in the twelve comparisons. The wave, source randomness and receiver are specified before the choices. It is an expensive imitation. It imports the quantum source's number distribution and does not explain it.

![Three successive intervals can suppress three different unwanted ports. Quantum predictions and sampled classical rates coincide under ordinary dimming.](profiles.png)

## When the proof survives

Resolve a gate into slots of nonnegative energy. In each slot a classical field can have its own total and Stokes vector. Use the same complementary analyzer directions in each slot. Uniform transmission scales all slots. A local receiver sees only the resulting profile, with the same response conditional on each draw and no dependence on the control label. Assume that after fixing its randomness the profiles producing silence form a **downward closed convex set**. This means that reducing a silent input keeps it silent and any fixed weighted average of two silent inputs also stays silent. A threshold on a positively weighted integral, a maximum or a norm has this property. The proof works pointwise for continuous profiles too.

Let $t$ be the worst A ratio in [60Y](angles-filter.md), with $h=\sqrt{(1+c)/2}$ as there. Suppose two distinct A axes each have a silent output at full power with signed directions $b,d$. For a dim output with direction $a$, we claim one can choose a **single** weight $w$ for the entire history such that

$$
\|ta-wb-(1-w)d\|\le1-t .
$$

- If $a=\pm b$, take $w=(1-t)/2$. The magnitudes of the two coefficients along $b,d$ are each at most $(1+t)/2$, hence the norm is at most $(1+t)h$. Interchange $b,d$ if needed.
- For the third axis take $w=1/2$. The squared norm is at most $t^2+h^2+2tc\le(1+t)^2h^2$, since the difference is $t(1-c)(1-t/2)$.

The filter condition gives $(1+t)h\le1-t$. Taking the dot product with the local Stokes vector in any slot gives $t(1+a\cdot r)\le w(1+b\cdot r)+(1-w)(1+d\cdot r)$. Use the local total energy and the minimum full transmission to restore units. Thus every dim profile is dominated by a convex combination of silent full profiles. A dim click rules this out, forcing two double axes. In B two silent outputs on one axis similarly dominate every dim profile by their half sum. The counting proof of 60Y now applies unchanged. The condition on silence is the familiar convex-sublevel property, with no differentiability assumption.

## A monotone receiver that breaks the proof

Take three equal slots, each with total energy two in chosen units. Point the Stokes vector along $+x,+y,+z$ in succession and conjugate at B. Each preferred port has minimum energy one across slots. Every unwanted port has one completely dark slot. A threshold on the **minimum** at 0.1 in A and 0.2 in B gives three dim corresponding successes among six choices at transmissions 0.16 and 0.49, and zero crossed successes at either comparison. Adding light can never turn a success into a failure. Yet the average of two silent profiles with different dark slots can activate the receiver. This is a failure of convexity.

## Exact imitation for all uniform transmissions

Here is a stronger mathematical counterexample, using three pure two-component waves in succession. The construction concerns the corresponding and crossed settings only. It predicts no signal from a remote choice in the local unconditioned statistics.

**Quantum calculation.** In any of the three conjugate bases the source of [60P](paired.md) gives two independent geometric occupations $N_+,N_-$, each with probability $(1-z)z^n$ and mean $\mu=z/(1-z)$. Counts on the two sides match before loss. This follows from the invariance of the matched sum within each total under $U\otimes\bar U$. A watched label with occupation $n$ and transmission times efficiency $w$ gives $1-(1-w)^n$ before dark events. Corresponding labels share the same $n$. Opposite labels have independent occupations. Summing these two cases gives the conventional determinant probabilities.

**Classical source.** Draw those same two integer labels as shared random numbers, once per pump. Each laboratory independently converts each label into a nonnegative scale $K$ as follows.

- For zero set $K=0$ and for one set $K=1$.
- For $n\ge2$ take $K=1/S$, where $S$ is the second smallest of $n$ independent uniform numbers on $[0,1]$.

The density of $S$ is $n(n-1)s(1-s)^{n-2}$. Thus

$$
\mathbb E[\min(1,wK)\mid n]=1-(1-w)^n,\qquad 0\le w\le1 .
$$

For $n\ge2$ differentiate the left hand side to obtain $\int_w^1 n(n-1)(1-s)^{n-2}\,ds=n(1-w)^{n-1}$ and use the value at zero. Equivalently this is the probability that the smallest uniform is below $w$ given that it is itself uniform below the second one. This step is a [standard mixture identity](profiles-protocol.md).

**Put the two scales into light.** At one laboratory let $H=\max(K_+,K_-)$, $L=\min(K_+,K_-)$. If $H=0$ send darkness. Otherwise put $r=L/H$. Choose $v\in[0,1/\sqrt3]$ and $s=1-r+rv$ such that $s^2+2v^2=1$. The left side increases from $(1-r)^2$ to at least one, and $s\ge v$. Use the three cyclic permutations of $(s,-v,-v)$ as successive unit Stokes vectors. Reverse all signs if the stronger label is minus. In B use the conjugate convention. Set the total energy in each slot to $2H/(1-v)$ in units of the linear response scale.

On any one of the three axes the stronger port has minimum $H$, since its lowest projection is $-v$. The other port has minimum $H(1-s)/(1-v)=L$. This works simultaneously on all three axes. The energy has finite mean since $\mathbb E[K\mid n]=n$ and the total at one lab is bounded by $6(K_++K_-)/(1-1/\sqrt3)$. There is no finite maximum, and the idealized scale has infinite second moment when $n\ge2$. Its resource cost cannot be inferred from a match of click rates.

**Counter.** Use a single, setting-independent law at each side. Take the minimum slot energy at the selected port and fire with probability that minimum times efficiency, clipped at one. Add the same independent dark events as in 60P. Uniform attenuation simply multiplies the minimum. The scale identity therefore reproduces the conditional quantum singles after averaging over local scales. Local scales and firing draws are independent given the shared labels. Products give the same joint probability for any two transmissions. Singles and joint probability fix all four cells. There is no need to fit different laws on different transmission grids.

## Independent checks and a selective shutter

The [simulation](profiles.py) generates the uniform order statistics and actual complex waves, projects them and computes conditional cell probabilities without using the target formula. [Data](profiles-data.csv) cover samples of 4,000 to 180,000, seed 612834, including unequal, zero and full transmissions. Errors are within six estimated standard errors plus 0.0002. The [deterministic replay](profiles-tests.csv) integrates the two parts of the clipped response using Gauss quadrature and sums through occupations 5, 12 and 32. The omitted probability is at most $2z^{N+1}$. With 20 nodes and cutoff 32 the largest cell discrepancy is below $10^{-14}$ at either brightness. Peak, norm and mean gates pass 40,000 random profile tests in the largest batch. The minimum gate deliberately fails.

**Proposed control.** Block exactly the middle interval of A on 50,000 fresh pumps, without shortening the detection gate. For a quantum source with one normalized temporal envelope of equal energy in the three intervals, this is loss of one third of its energy. At $\mu=0.08$ the local A probability becomes $1-0.9999/(1+0.08(0.80)2/3)=0.04102$. For the three-slot minimum gate it is just the dark probability 0.0001. Before running, bound all local rate errors by 0.002. For the imitation a residual middle-slot fraction $\ell$ increases the click probability by at most $0.8\ell\,4\mu/(1-1/\sqrt3)$ by the energy bound. Verify extinction, waveform, recovery, complete gate counts and dark rates independently. Above 0.02056 reject this imitation, below it reject this particular nominal quantum benchmark, with either conditional directional error below $10^{-14}$ by Hoeffding. This separates two stipulated devices. It assumes the shutter actually addresses a whole required interval of the alternative receiver.

The geometry of time helped identify the loss of information. A single binary record cannot say whether the apparatus integrated a pulse or required a succession of subpulses. The classical imitation is more complicated than the quantum account. Neither its imported random integers nor the clipping scale follow from a minimum in time space.
