# 63A · Four simple probes match the best guarantee with an entangled reference

[Index](README.md) · [Prior work and test design](product-protocol.md) · [Program](product.py) · [Data](product-data.csv) · [Joint probes](product-tests.csv) · [Grid](product-grids.csv) · [Time scan](product-series.csv) · [Replay](README.md#replay)

Four preparations and a single yes-or-no analyzer per launch give the **best guaranteed probability difference** between the two allowed families of devices. In this problem even someone with a perfectly isolated entangled partner can guarantee no more from one use.

In the [example](product-data.csv), at time 0.5 the old calculation guaranteed a difference of 0.06661. An explicit pair allowed at most 0.07772. The exact value to five decimal places is **0.07726**. A guess based on one reading is right at least 53.86% of the time before calibration error. The two numbers are different because a probability difference of 0.07726 can come from probabilities of 0.53863 and 0.46137.

![An auxiliary angle determines the minimum. The exact signal falls between two earlier curves and vanishes near 0.739](product.png)

## Precisely what can change between devices

Keep [62Z](private.md). Each frequency $\omega$ is the bare gap divided by $\hbar$. The two alternatives may have different bounded, time-varying interactions and hidden systems. In frequency units the generator is
$$
\omega |1\rangle\langle 1|\otimes I+I\otimes H_E(t)+V(t),\qquad
V=X\otimes C_x(t)+Y\otimes C_y(t),\qquad \|V(t)\|\le g .
$$
The coefficients are Hermitian, with bounded measurable generators admitting a unitary propagator as in [62W](disk.md). Each device acts on the bit by a channel independent of the experimenter's random choice. The hidden state is initially independent of both bit and reference. There is no access between preparation and the final read. An arbitrary unknown longitudinal field could change the very frequency being inferred and is excluded.

For a strategy with a private preparation label or an untouched reference and a final binary decision, form the probability of deciding for the lower frequency under the lower hypothesis **minus** that probability under the higher hypothesis. Take the infimum over allowed device pairs. Call the supremum of this guarantee over strategies $m$. The optimal equal-prior success is $(1+m)/2$. The strategy below also guarantees this success separately on each hypothesis.

Set
$$
L=gT,\qquad a=\tfrac12|\operatorname{Arg} e^{i\Delta T}|,\qquad \alpha=a/2
$$
for frequency difference $\Delta\ge0$ and wait $T$. These are all dimensionless. Restrict to $0\le L\le\pi/4$.

* If $L^2\ge\alpha(\pi-\alpha)$, [62Z](private.md) constructs identical channels and $m=0$. Guess fairly in that case.
* Otherwise the exact answer is
$$
\boxed{m=\min_{0<\lambda<\pi/2}
\frac{\cos^2\sqrt{L^2+(\lambda-\alpha)^2}}{\sin(2\lambda)}.}
$$

## Proof from the two shadows of one point

Prepare $(|0\rangle+f|1\rangle)/\sqrt2$ for uniform $f=1,i,-1,-i$. Rotate the final analyzer by the preparation phase and by the midpoint of the shorter arc between the two free rotations. Measure the perpendicular component, positive toward the lower-frequency prediction. At opposite free directions either consistent arc works. Record one sign. The label stays with the experimenter.

For $w=\langle X\rangle+i\langle Y\rangle$, the measured mean uses one component of $\mathbb E[\overline f\,w_{\rm out}(f)]$. Remove the free rotation. By [the coherence calculation](private.md) this complex response is $u^2$ where $u(0)=1$ and $|\dot u|\le g\sqrt{1-|u|^2}$. For each alternative reflect the disk if necessary so $\phi=\arg u(T)$ increases toward the common midpoint. The mean signed in favor of the correct device is
$$
F=|u|^2\sin(a-2\phi)=2xy,\qquad
x=|u|\cos(\alpha-\phi),\quad y=|u|\sin(\alpha-\phi).
$$
By [the angular bound](meridian.md), $|\phi|\le\pi/2-\sqrt{(\pi/2)^2-L^2}<\alpha$. Hence $0<\alpha-\phi<2\alpha\le\pi/2$, with both coordinates positive. This condition matters for the next step.

For any such point,
$$
2xy=\min_{0<\lambda<\pi/2}
\frac{(x\cos\lambda+y\sin\lambda)^2}{\sin(2\lambda)}.
$$
Subtracting $2xy$ leaves a square divided by $\sin(2\lambda)$, with equality at $x\cos\lambda=y\sin\lambda$. Instead of trying to make the radius and angle separately unfavorable, we can bound **one projection at a time**.

Put $\beta=\lambda-\alpha$. For $T>0$ let $b(t)=\operatorname{Re}(e^{i\beta t/T}u(t))$. Its final value is the projection in the numerator before squaring. By Cauchy–Schwarz,
$$
|\dot b|\le g\sqrt{1-|u|^2}+\frac{|\beta|}{T}\sqrt{|u|^2-b^2}
\le\sqrt{g^2+(\beta/T)^2}\sqrt{1-b^2}.
$$
Integrate from $b(0)=1$ using the inverse cosine, or first apply it to $(1-\epsilon)b$ and take $\epsilon\downarrow0$. Thus
$$
b(T)\ge\cos\sqrt{L^2+\beta^2}>0 .
$$
Positivity follows from $|\beta|\le\pi/2-\alpha$ and the strict separation condition. Squaring is safe. Taking the minimum proves the claimed guarantee for each signed mean and hence for the difference of the two positive-event probabilities. The ratio diverges at both ends in this region, so it attains an interior minimum.

## One physical pair limits every reference strategy

At a minimizing $\lambda$, take the two [phase-averaged drives of 62Z](private.md) at full strength $g$. For $L>0$ use $p=\beta/L$ in the reflected coordinates, reversing its sign on reflection. Explicitly the lab fields have
$$
u_x+i u_y=g f_0 e^{-i(\omega+2pg)t},
$$
where $f_0$ is a separate uniform four-phase register independent of the preparation. For positive $\operatorname{Arg} e^{i\Delta T}$ use $-p$ for the lower frequency and $p$ for the higher. Reverse the signs for negative principal angle. In reflected coordinates with $r=\sqrt{L^2+\beta^2}$ the solved field gives
$$
e^{i\beta}u(T)=\cos r+i(\beta/r)\sin r .
$$
This saturates the projection inequality. The actual $F$ is at most the ratio at this one angle, and the preceding guarantee bounds it below by the same minimum. Thus $F=m$ on both sides. For $g=0$ the same projection identity holds with $u=1$, giving $m=\sin a$ as expected for free evolution.

The phase averages multiply the vertical Bloch component by the same factor $2|u|^2-1$ on both devices. In the midpoint frame the complex multipliers of $w$ are conjugate, with imaginary parts $\pm m$ up to choice of sign. For any joint input with reference, write the density matrix in bit blocks as
$$
\rho=\begin{pmatrix}R&S\\S^\dagger&Q\end{pmatrix}.
$$
The output difference has zero diagonal blocks and off-diagonal blocks of the form $\pm 2im S$ and its adjoint. Its half trace norm equals $2m\|S\|_1\le m$. To see the inequality, factor $\rho$ as a matrix times its adjoint with block rows $A,B$. Then
$\|S\|_1=\|AB^\dagger\|_1\le\sqrt{\operatorname{tr}R\,\operatorname{tr}Q}\le1/2$.
No binary effect can distinguish this pair with a larger probability difference. A stored classical label is a special case of such a reference. This proves optimality without requiring a general exchange of supremum and infimum.

## Comparison and falsification

At $\omega=0.25$ versus $1.25$, $g=1$ and the preselected $T=0.5$, a positive vote chooses the lower frequency. Allow absolute signed-mean error 0.003. With independent reinitialization the worst correct-vote probability is at least $(1+m-0.003)/2$. **1,727** is the first odd majority size with binomial wrong-decision probability below 0.001 per hypothesis using the grid lower estimate. A Hoeffding bound gives 2,506 trials, or 2,507 to avoid ties. On a known reference device a wrong majority rejects that calibrated specification at this risk. On an unknown device majority only chooses between the two hypotheses. Neither test establishes the model class. No collective many-use optimum is claimed.

Independently check the clock, preparation and analyzer axes for all four phases, transverse norm, absence of additional longitudinal shift and fresh environmental state. Keep all trials, including failed reads with a previously specified fair random vote. Include their effect and timing uncertainty in the error budget. A correlated preparation tag can defeat the comparison at this very time, as the [disclosure control](private-data.csv) shows. The extra delays and frequencies are numerical checks, with no additional decision tests.

## Numerical audit

Run **python3 -B product.py** here. A bounded scalar search gives the candidate. An independent [mesh check](product-grids.csv) increases the number of intervals from 256 to 262,144. To test a lower estimate $h\in[0,1]$, subtract $h\sin(2\lambda)$ from the numerator. The second derivative of this difference has magnitude at most 6. Indeed the radial and tangential Hessian eigenvalues of $\cos^2 r$ are $-2\cos(2r)$ and $-\sin(2r)/r$, both bounded by 2, and the subtracted term adds at most 4. Nodal margins of $6\,\delta\lambda^2/8$ therefore suffice by linear interpolation, including at the two ends. The smallest interior sampled ratio gives the upper estimate. This bounds discretization error in exact arithmetic. Floating-point roundoff is not interval-certified. The primary bracket is 0.07726179863 to 0.07726179895 rounded outward.

Direct laboratory propagation of the two basis columns by DOP853 checks both four-probe scores and the maximally entangled output distance within $10^{-8}$. [360 additional joint inputs](product-tests.csv) with a three-level reference at seed 630101 respect the ceiling. The free, wrapped and coincident cases are included. [The time scan](product-series.csv) preserves the older lower and upper comparisons. The proof handles all references. The simulation tests its implementation.

This reduces an uncertain channel problem to one angle. It assumes quantum preparations, the probability rule, a clock, a bit and a calibrated class of interactions. It neither predicts which individual record will occur nor fixes the conversion from frequency to energy.
