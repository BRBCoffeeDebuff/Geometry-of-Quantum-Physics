# 61M · Three stretches of time constrain every pulse shape

[Index](README.md) · [Prior work and test design](budget-protocol.md) · [Program](budget.py) · [Data](budget-data.csv) · [Mean-only bound](budget-lag.csv) · [Controls](budget-tests.csv) · [Replay](README.md#replay)

An experimenter cannot try every possible pulse shape. But if the receiver respects optical ordering on whole input spaces, three measurements of how its sensitivity is distributed in time can limit the response to **any** unit pulse. These are sums over modes. They can be much harder to measure than three ordinary pulse readings.

There is also a simpler proof of the [limiting result](purity.md). Divide the history into time intervals. Each interval must leave some response that signals in the preceding intervals cannot erase. Those protected parts point in mutually perpendicular directions. Only the remainder can build up coherently.

![A finite bound compared with direct calculations, and a global bound inferred only from excess lag](budget.png)

## A finite inequality

Use [61K](purity.md) with maximum delay one in the chosen units, $0<w<1$, a positive operator $Q$ of trace one, and normalized sensitivity $q(I)=\operatorname{Tr}(P_I Q)$ on age interval $I$. Here $P_I$ restricts an input to those ages. This section also applies to **discrete ages** with the indicated endpoints on the grid and exact right shifts. Choose a positive integer $N$ and put $\ell=1/(2N)$. Measure
$$
b=q([0,\ell)),\qquad p=q([1/2,1)),\qquad f=q([0,1)).
$$
All intervals include the lower edge only. Require $Q\succeq wS_\tau Q S_\tau^\dagger$ at $\tau=1$ and $\tau=1/2+j\ell$ for $0\le j<N$. Define $s=p-Nwb$ and $\epsilon=1-f/(1-w)$. Both must be nonnegative. The maximum response to an arbitrary unit waveform satisfies
$$
\boxed{\|Q\|_{\rm op}\le\epsilon+
\frac{1+1/w}{1-w}\left(\sqrt{wb+s}+\sqrt{s}\right)^2.}
$$
Cap the right side at one. The finite list of order conditions still quantifies over **all waveforms**. A few calibrated probes cannot verify that premise on an unrestricted input space. The result is useful for rejecting a model that makes this promise.

### Why orthogonality appears

Let $V=Q^{1/2}$. The reading of input $x$ is $\|Vx\|^2$. Divide the later half $B=[1/2,1)$ into intervals $Y_j=[\tau_j,\tau_j+\ell)$ starting at the listed $\tau_j$. Write $r_j=q(Y_j)-wb$. Each is nonnegative, since translating the first small interval gives $Y_j$ and the comparison is positive. They sum to $s$.

For $x$ supported in $Y_j$ and $z$ supported in earlier intervals of $B$,
$$
\|V(x+z)\|^2\ge w\langle S_{\tau_j}^\dagger x,Q S_{\tau_j}^\dagger x\rangle.
$$
The backward shift removes $z$. Minimize the left side over $z$. It becomes the squared distance from $Vx$ to the closed span of the earlier images. Thus the part of $Vx$ **in** that span has squared norm at most
$$
\langle x,(Q-wS_{\tau_j}QS_{\tau_j}^\dagger)x\rangle\le r_j\|x\|^2.
$$
The last bound uses positivity and the trace on $Y_j$. This is the [usual projection principle](budget-protocol.md).

For a sum of inputs $x_j$ the perpendicular remainders are mutually orthogonal by construction. Each has squared norm at most $q(Y_j)\|x_j\|^2\le(wb+s)\|x_j\|^2$. The sum of the parallel parts has norm at most $\sum_j\sqrt{r_j}\|x_j\|\le\sqrt{s}\|x\|$. Hence
$$
\|VP_B\|\le\sqrt{wb+s}+\sqrt{s}.
$$
Translation by $1/2$ takes the first half into the second, so the operator norm for the first half is at most $\|VP_B\|/\sqrt w$. Combining the halves by Cauchy–Schwarz gives $\|VP_{[0,1)}\|^2\le(1+1/w)\|VP_B\|^2$.

### Why the bound reaches arbitrarily old inputs

Put $R=(Q-wS_1 Q S_1^\dagger)/(1-w)$. This is a positive trace-one operator. On the first interval its compression is the corresponding compression of $Q$ divided by $1-w$. Its trace outside that interval is $\epsilon$. The norm of a positive operator on two orthogonal input spaces is at most the sum of its two compressed norms, by applying Cauchy–Schwarz to the two images under its square root. This bounds $\|R\|$ by the displayed right side. Finally
$$
Q=(1-w)\sum_{j\ge0}w^j S_j R S_j^\dagger
$$
by telescoping, with remainder trace tending to zero. Consequently $\|Q\|\le\|R\|$, completing the proof. This step assumes an untruncated half-line on which the right shift preserves norm. A finite horizon matrix alone does not justify using $\epsilon$.

## A numerical rate from mean time alone

Restore the continuous half-line and the comparisons at **every** lag from zero to one. Let $a=\sqrt w/(1+\sqrt w)$, let $\delta=m(Q)-\sqrt w/(1-w)$ be excess mean lag in units of maximum delay, and choose $N$ with $\ell<a$. Set
$$
v=\delta\,\max\left\{\frac1{1/2-a},\frac{Nw}{a-\ell},Nw\right\}.
$$
Then
$$
\boxed{\|Q\|_{\rm op}\le
\delta+(1+1/w)\left(\sqrt{1/N+v}+\sqrt v\right)^2.}
$$

To check the constants use the two nonnegative pieces of $\delta$ in [61K](purity.md#1-the-sensitivity-densities-must-converge). The excess number of full intervals is the mean number for $R$, so $\epsilon\le\delta$. On the first interval write $q(t)=(1-w)(h(t)-b_{\rm old}(t))$ where $h$ is the folded density and $b_{\rm old}$ folds the later part of the density of $R$ forward. It has area $\epsilon$. With $M$ the essential supremum of $h$ before $a$, cancellation of the two plateau contributions gives
$$
\frac{s}{1-w}\le\int_B(h-wM)+Nw\int_0^\ell (M-h)+Nw\epsilon .
$$
The first two integrals use disjoint parts of the within-interval cost with weights at least $1/2-a$ and $a-\ell$. Thus $s/(1-w)\le v$. Use $wb\le p/N\le(1-w)/N$ in the finite inequality.

Taking $N=\lceil\delta^{-1/2}\rceil$ for sufficiently small positive $\delta$ gives $\|Q\|_{\rm op}=O_w(\sqrt\delta)$. At zero gap one may send $N$ to infinity directly. Since $\operatorname{Tr}Q^2\le\|Q\|_{\rm op}$, this also proves the vanishing purity in 61K without passing to pointwise limits of integral kernels. We have not proved this rate optimal. At $w=0.25$ and $\delta=10^{-6}$ the upper bound is 0.023981. Measuring such a small excess reliably would be demanding. The three-mass version can be more informative when the pulse modes are known.

## Calibration and an explicit failure

For $w=1/4$, $N=12$ and $(b,p,f)=(0.0625,0.1875,0.75)$ both slacks vanish. The first bound gives 0.10417. Allow errors of 0.001 in each mass. In the upper bound use $b+0.001$ in $wb$, $p+0.001-Nw(b-0.001)$ for $s$, and $f-0.001$ when bounding $\epsilon$. The ceiling rises to **0.27939** rounded up.

The same age masses without ordering can give maximum response **one**. Replace a positive discrete response by the projector onto the vector with components $\sqrt{q_i}$, where $q_i$ are its diagonal masses. It preserves every individual bin reading but can concentrate the entire budget onto a single input. [The controls](budget-tests.csv) retain negative comparison eigenvalues for this replacement. This also shows why an independent test pulse adds information.

**Possible rejection using unit excitations.** In a discrete model with exactly one mode per bin and 24 bins per delay, suppose the trace-one calibration is independently guaranteed. An ordinary single-excitation detector effect gives mean response $\langle x,Qx\rangle$. On each calibration trial choose one of the first 24 orthogonal bins uniformly. Multiply the joint indicator of selection in the desired interval and detection by 24. Its mean equals that interval's mass. Use all pulses. To give each of the three means a statistical allowance of 0.0008, Hoeffding with two-sided error $2/800$ each needs at most 3,008,075,328 independent trials for the common sample. Reserve a further 0.0002 systematic allowance **in mass units**, including dark counts, unmeasured modes and trace calibration. The high sample cost is a drawback of this conservative design.

On 8,356 independent held-out single-excitation probes in one predetermined waveform, allow 0.02 statistical error and 0.002 systematic error in its detection probability. Reject the joint order and calibration model when the observed rate minus 0.022 exceeds the conservative bound computed from the actual calibration. Four two-sided Hoeffding bounds give total sampling error at most 0.01 plus the risk of failed systematic guarantees. For the example a rate above 0.30139 suffices. Account for missed records adversely. The deliberately coherent replacement responds with probability one on its matched waveform. This is a counterexample, not a suggested prediction for a generic laboratory detector. Treat scans of other $N$ values as design calculations.

## Reproduction and scope

The [simulation](budget.py) forms a normalized mixture of shifted complex modes with geometric staircase weights. The shift comparison holds for all grid delays through a full period by the mixing weights. It varies 48 and 96 bins per period, three mode widths, aligned and randomized phases, five partitions and observation lengths from 2 to 32 periods. Seed 613713. The [table](budget-data.csv) diagonalizes each compression as a banded matrix. Its maximum eigenvalue bounds the whole answer from below, while adding the omitted trace bounds it from above by the same square-root argument. A separate dense construction tests all shifts for the smaller size. Tolerance $10^{-9}$. The [mean-only curve](budget-lag.csv) uses the analytic continuum bound. Increasing the number of groups need not improve a measured bound because the accumulated slack may grow.

**Assessment.** Orthogonal projection replaces the longer limiting argument and yields an explicit finite inequality. This is an explanatory improvement for a restricted detector. It leaves the trace normalization, the physical mechanism for addition of powers and the single-excitation readout as assumptions. The large calibration cost is a reason to ask what can be measured more directly.
