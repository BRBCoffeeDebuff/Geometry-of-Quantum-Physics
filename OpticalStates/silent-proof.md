# 36M · Positive optical states from threshold probabilities

[Read first](silent.md) · [References](silent-protocol.md) · [Costs and failures](silent-check.md) · [Mathematical input from 36L](screen-proof.md)

## Premises and claim

For an input to $D<\infty$ modes let $Q(z)$ be the chance all arms stay quiet against displacement settings $z\in\mathbb C^D$. Use dimensionless amplitudes and $d\lambda_D=d^{2D}z/\pi^D$. Count coordinates in the complex mode description, with one area scale fixed by a vacuum wave calibration.

1. $Q$ is continuous and belongs to $[0,1]$. Independent preparations multiply their functions. A wave at $w$ has response $e^{-|z-w|^2}$, including the empty case $w=0$. Displacing translates the argument. A passive unitary network rotates the arguments by its inverse. Arbitrarily many independent references and finite networks are permitted.
2. Every launch produces one joint pattern of quiet and click outcomes. For **any** subset $A$ the probability of silence throughout $A$ ignoring the rest is
   $$
   \Pr(0_A\mid z)=\int Q(z_A,w_{\bar A})\,d\lambda_{\bar A}(w).
   \tag{1}
   $$
   This holds at the output of every allowed circuit. The right side is independent of settings outside $A$. In particular $A=\varnothing$ fixes normalization. The joint probabilities of all bit strings must be nonnegative. No number-resolving measurement or first-mark derivative is assumed.
3. For more than one unknown mode the construction uses one extra resource, independent copies of a one-mode signal with a zero of its quiet probability at an accessible displacement. One can translate to put that zero at the origin. The input itself is subject to 1 and 2. No specific single-excitation preparation is supplied.

**Conclusion.** There is a unique positive trace-one operator $\rho$ representing the quiet function as $Q(z)=\langle z|\rho|z\rangle$ in conventional coherent-state coordinates. Independent preparations and passive transformations have their usual density-operator representatives. All calibrated threshold patterns have the usual quantum probabilities. Conversely those quantum probabilities satisfy 1 and 2, and a known one-photon input is an example of resource 3. This is a statement about statistics accessible through the given controls. An unobserved label can remain inaccessible. No energy per click or dynamics of actual detection follows.

The Gaussian wave response can itself be approached by [the earlier mixer and clock comparison](clock-proof.md), but that argument must then apply to these physical quiet tests. It only fixes the waveform units up to calibration. The marginal law is separate. In conventional optics it follows immediately from integrating $|w\rangle\langle w|$ over $d\lambda$ to give the identity. A direct verification integrates the diagonal terms of the number expansion and averages unequal powers over phase.

## A weak tap gives the local inequality

Append a blank input at a chosen output and rotate with a splitter of power fraction $0<r<1$ into the tap. The amplitude fractions are $\sqrt{1-r}$ and $\sqrt r$. Apply the desired displacement before this last rotation, or equivalently rotate its settings together with the amplitudes. Measure both arms. If both stay quiet the probability is the original function $f(z)$ at that setting. If only the main arm is required to stay quiet, integrate over the tap setting in (1). In the coordinate of that arm this gives
$$
T_r f(z)=\int_{\mathbb C} e^{-(1-r)|u|^2} f(z+\sqrt r\,u)\,d\lambda_1(u).
$$
The sign of $u$ is immaterial. The Gaussian factor is the added vacuum response evaluated on the other inverse coordinate. The joint probability of main quiet and tap click is $(T_r-I)f$ by subtraction.

With a separate tap on each $j\in S$ and all other outputs required to be quiet, inclusion–exclusion on that one pattern of measured bits gives
$$
\left[\prod_{j\in S}(T_{r_j}^{(j)}-I)\right] Q_{\rm out}(z)\ge0. \tag{2}
$$
This step uses the full joint law. Monotonicity of the separate probabilities would not imply these mixed signs. No conditional division by a rare success probability is involved.

Writing $D_j=\Delta_j/4=\partial_{z_j}\partial_{\bar z_j}$, Gaussian convolution gives
$$
T_r^{(j)}=(1-r)^{-1}\exp\left(\frac{r}{1-r}D_j\right).
$$
Thus $(T_r^{(j)}-I)/r\to I+D_j$. The prefactor matters for the identity term. For a weak proof, multiply (2) by a nonnegative smooth compactly supported $g$ and integrate. Move the symmetric convolution differences onto $g$. After division by $\prod_j r_j$ the resulting functions converge in $L^1$ to $\prod_j(I+D_j)g$. Indeed each quotient is an integral of the derivative of $T_v$ over $0\le v\le r$ divided by $r$. On such test functions each derivative is a bounded scalar combination of Gaussian averages of $g$ and $D_jg$ as $r\downarrow0$. Products work by the same argument on the finite family of mixed derivatives and strong $L^1$ continuity of Gaussian averages. Boundedness of $Q_{\rm out}$ suffices. We have obtained precisely [36L, Eq. 2](screen-proof.md#statement).

In particular even bounded measurable quiet functions satisfy the weak inference. The Gaussian smoothing and tightness argument there supplies a continuous representative. Equality at the exact settings, including a proposed sharp zero, uses the continuity in premise 1 or an independent specification of that representative.

For one unknown mode, polynomial factorization in [36L](screen-proof.md#first-suppose-the-kernel-is-entire) requires only waves and vacuum. The conclusion therefore already holds for every one-mode input, including the auxiliary source. This order avoids assuming a quantum representation of the multimode signal.

## Where the extra input comes from

Use the one-mode result for the specified dark source. Its positive trace-one table $H$ has $H_{00}=Q(0)=0$. Let $k\ge1$ be the first index with $H_{kk}>0$. Positivity gives $|H_{ij}|^2\le H_{ii}H_{jj}$, hence all rows and columns below $k$ vanish. The integer here is inferred from the analytic response. It was not read off a counter.

Mix that source with vacuum, sending a small power fraction $t$ onward and requiring quiet in the discarded port. In the formal kernel of [36L, Eq. 3](screen-proof.md#statement) each coefficient $H_{ij}$ acquires $t^{(i+j)/2}$. This follows by setting the quiet port's argument to zero after the inverse rotation and removing the common Gaussian. Divide the unnormalized contribution by $H_{kk}t^k$ and take $t\downarrow0$. Only the $k,k$ coefficient survives. This is the familiar [noiseless attenuation](silent-protocol.md) filter in the already derived one-mode table.

To see why this works **inside** a test of an unknown multimode input, first smooth that unknown input alone as in 36L. Use (2) to take the tap limits in the entire joint circuit at fixed $t$. A specified first-mark pattern at zero now extracts a finite-degree coefficient in the product of the smooth signal kernel and the known source kernels. A nonnegative inequality results for each $t$. Taking the filter limit next involves only finitely many terms for that pattern.

Distribute the filtered auxiliary equally among $k$ arms. Use first-mark coefficient tests on $k-1$ arms and feed the last into the desired circuit. The leading term of the joint inequality has a single remaining excitation in that last arm. Its weight is
$$
H_{kk}\, t^k\,\frac{k!}{k^k}.
$$
This is the coefficient of equal single occupations in the $k$-fold expansion. For $k=1$ no auxiliary division is needed. For multiple auxiliary slots take independent copies, multiplying these positive weights. After division and the limit we have every quadratic-form inequality (4) of [36L](screen-proof.md). Finish that proof with the removal of signal smoothing. In particular a strictly negative target would imply a negative event at some finite set of positive settings. Neither a freely reusable postselected state nor a successful event of probability zero is needed.

Once the representation is obtained, the physical threshold law follows by (1) and inclusion–exclusion. The probability of each pattern is uniquely determined by the probabilities of quiet subsets. The same equations are the known [forward optical prescription](silent-protocol.md).

## What the assumptions exclude

* **Integration versus mere normalization.** The empty-subset case of (1) already gives total integral one. Requiring just this normalization and valid single-port curves does not suffice. The [rejected cloud](screen-check.md) has both. It violates (2) at finite taps. The contradiction specifically uses the prescribed probabilities of proper subsets. If one kept only a specified all-quiet probability in each setting, assigning every other launch to all-click would always give a joint distribution. That assignment generally makes a local marginal depend on another setting and fails (1). It is a counterexample only to the stripped-down all-quiet premise, not a local physical model. Whether a weaker independent locality premise can replace the integral rule is open.
* **Vacuum in the auxiliary.** If a vacuum weight is present, the leading term of the unguarded attenuation expansion is instead vacuum. In a test extracting $k-1$ first marks, all levels below $k-1$ are eliminated automatically. A vacuum admixture alone therefore does not destroy the higher-$k$ example when $k\ge2$ and level $k-1$ is absent. A small population at $k-1$ can dominate the selected input as $t\to0$. For $k=1$ this contaminating level is precisely vacuum. A nonzero gap in support can serve the same purpose as a zero at vacuum if its location is independently known. No universal purification claim follows.
* **Finite taps and losses.** The approximation of a one-photon test by a weak reflection and a quiet main arm is [Rohde's scheme](silent-protocol.md). In conventional notation the accepted effect on one mode is $\sum_{n\ge1}r^n |n\rangle\langle n|$. After division by $r$ the error in operator norm is at most $r$ for ideal detectors. Absolute error before division can overwhelm a tiny joint event. Unmonitored loss changes the blank law of the incident field. It may instead be incorporated into the definition of the state presented to the ideal apparatus if all the rotation, reference and marginal assumptions still hold at that plane.
* **Universality.** The optical coordinate space, Gaussian reference, product and rotation laws, displacement controls and integration law carry physical content. A proof of the state representation under those assumptions does not determine a microscopic Hamiltonian, an energy scale or a definite event.
