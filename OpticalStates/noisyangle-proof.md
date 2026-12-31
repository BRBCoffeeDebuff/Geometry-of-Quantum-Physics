# Support and positivity in a noisy angle reader

[Reader](noisyangle.md) · [Checks](noisyangle-check.md) · [Literature and protocol](noisyangle-protocol.md)

## 1. When does darkness propagate?

Suppose the setting changes only the law $P_\theta$ of an input to a fixed reader. Include any fixed randomization in its conditional response $0\le f(y)\le1$. A zero event rate $\int f\,dP_0=0$ forces $f=0$ almost everywhere under $P_0$. Whenever $P_\theta\ll P_0$, its rate is still zero. This holds for every finite shift of a nonsingular Gaussian. Equality of topological supports alone is insufficient.

Thus exact silence of the double event at the reference prevents it from appearing anywhere along such a controlled path. Coupled to the [58B premises](fouronly-proof.md) this would force zero aligned variance. But if the **whole** analyzer family is programmed solely through mutually absolutely continuous inputs, it cannot reproduce the determinant law. For example an aligned setting puts probability one on a single pair, while the tetrahedral setting gives positive probability to five others. This failure concerns a fixed reader. Changing the actual optical mixer is outside this particular control restriction.

For a scalar observation with density $(\alpha+1)x^\alpha$ on $[0,1]$, $\alpha>-1$, translating by $-h$ creates mass $h^{\alpha+1}$ below zero for $0<h<1$. This is also the largest probability of an originally dark event because no other part of the shifted law is singular relative to the original. Density constant at the edge gives a linear onset. A vanishing power gives sublinear onset. If $h$ is the displacement itself this comparison is direct. A pulse norm and an angle need their own conversion law.

At nonzero baseline $\beta$ with a unit-variance Gaussian shifted by $h$ the tight upper probability is $\Phi(\Phi^{-1}(\beta)+|h|)$. The optimal event is the upper or lower tail by the [likelihood ratio test](noisyangle-protocol.md). This is why an apparently dark finite data set cannot be treated as an exact zero.

## 2. Restricted target

Consider only a phase-matched rotation through $\theta$ of original tetrahedral outputs 1 and 2. Keep 3 and 4 fixed. Let $x=2\theta$ modulo $2\pi$. For the ordinary filled pair,
$$
P_{12}=P_{34}=1/6,\quad P_{13}=P_{14}=(1+V\sin x)/6,\quad
P_{23}=P_{24}=(1-V\sin x)/6,\qquad V=\sqrt3/2.
$$
The first two minors keep their modulus. Weight one becomes $(1+\sin x/\sqrt3)/2$. The two remaining pairs containing 1 have equal probabilities because the projection directions of 3 and 4 are reflected across the plane of 1 and 2 on the globe and the phase-matched turn stays in it. Subtract $1/6$ from that weight and halve. The other two follow similarly.

Only $Y=x+\xi$ modulo $2\pi$ reaches the reader. Its response probabilities are nonnegative functions of $Y$ summing to one. Additional fixed randomness is allowed. The observed laws equal the convolution of those functions with the even noise distribution. The task is to reproduce the ideal rates at every $x$ on this circle. Feeding $Y$ to the ideal response without correction gives the ordinary blurred prediction, with $V$ replaced by $V E\cos\xi$. This is also the conventional quantum prediction if the **actual setting** jitters by $\xi/2$.

## 3. Wrapped Gaussian

For angular jitter of standard deviation $s$ before wrapping the physical angle modulo $\pi$, the multipliers on the doubled angle are $\lambda_k=\exp(-2k^2s^2)$. None vanish. Fourier uniqueness for bounded functions therefore forces the reader to use the displayed six probabilities with $V$ replaced by $A=V/\lambda_1$. This is possible precisely when

$$
s\le\sqrt{-\log V/2}=0.26818001\ldots\ \text{radians}.
$$

The bound includes all randomized decoders. A formal inverse with negative entries is not an output law. Clipping changes the prediction.

## 4. A noise law with missing harmonics

With probability $1-e$ take jitter uniform on $[-\pi/6,\pi/6]$ in physical angle. With probability $e$ choose an entirely uniform angle. Write
$$
\lambda_0^\ast=\frac{3\sqrt3}{2\pi},\qquad
\lambda_1=(1-e)\lambda_0^\ast,\qquad A=V/\lambda_1 .
$$
The box multiplies harmonic $k$ by $\sin(k\pi/3)/(k\pi/3)$. Every nonzero multiple of three disappears. The uniform part leaves every nonconstant harmonic zero.

**Exact threshold for arbitrary readers.** Necessarily $e\le1-V=0.133974596\ldots$. Indeed each output pair has mean probability $1/6$ over uniform settings. Hence the uniform component alone contributes $e/6$ to each at every setting. The smallest target is $(1-V)/6$.

For sufficiency let $m(y)$ and $M(y)$ be the minimum and maximum of the three numbers $\sin(y+2\pi j/3)$, $j=0,1,2$. Both are $2\pi/3$-periodic and their means are $-\lambda_0^\ast$ and $\lambda_0^\ast$ by integrating one sine arch. Use
$$
p(y)=\frac{1-A\lambda_0^\ast+A(\sin y-m(y))}{6},\qquad
q(y)=\frac{1-A\lambda_0^\ast+A(M(y)-\sin y)}{6}.
$$
Give each of the two increasing pairs $p$, each decreasing pair $q$ and each constant pair $1/2-p-q$. The first two are nonnegative since $A\lambda_0^\ast=V/(1-e)\le1$. For the last two, $M-m\le\sqrt3$ and hence $6(p+q)\le 2+A(\sqrt3-2\lambda_0^\ast)\le\sqrt3/\lambda_0^\ast<3$. The box replaces the extrema by their means while attenuating the sine. The three desired formulas follow. This construction even handles a small uniform contamination, so both noise laws can have strictly positive densities everywhere.

A simpler reader replaces the sine in the six target probabilities by the [standard third harmonic modification](noisyangle-protocol.md), with response contrast $A$ multiplying $\sin y+\sin(3y)/6$. The maximum absolute value is $\sqrt3/2$, from the cubic in $\sin y$. This succeeds only up to $e=1-\pi\sqrt3/6\approx0.09310$. It has the extra feature that the constant pair probabilities remain fixed before averaging. The more general construction can redistribute those probabilities within the reader.

At $e=0.05$ both constructions work. A wrapped Gaussian with the **same** first multiplier $0.785643676$ has $s=0.34731249$ radians and fails. Its inverse would need a probability of $-0.0170522$ at the trough. Both readers would give identical results if they simply used their noisy input as the actual angle. The difference is in which corrected laws they can realize.

## 5. Interpretation

The exact distinction exploits a Fourier zero and can be ill-conditioned. Tiny additional changes in the noise kernel that restore missing harmonics can alter exact feasibility while leaving a nearly correct program useful. The numerical and finite-precision claims are separate. A decoder here presupposes the desired angular law, a stable noise distribution, two whole outputs and the calibration of a unit. It cannot supply those features as consequences of a surface.
