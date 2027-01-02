# 64Z · Two date windows predict an untested interference pair

[Index](README.md) · [Prior work and test design](lastdate-protocol.md) · [Program](lastdate.py) · [Data](lastdate-data.csv) · [Short grid](lastdate-short.csv) · [Trials](lastdate-trials.csv) · [Replay](README.md#replay)

Try the [date and phase comparison](datepairs.md) twice. First use dates 0, 1, 2, 3. Next use 1, 2, 3, 4. Keep the same detector and the same four date labels, so 0 and 4 share one label like two successive visits to twelve on a clock.

**Neither test ever mixes dates 0 and 4.** Yet if the two scores reach their largest possible values, this missing pair must have perfect phase contrast after correcting for the reported angle. A near miss gives a quantitative prediction too. In our example a combined shortfall of .00374 forces a contrast of at least .9401.

![Two overlapping windows, the held-out pair, and the lower envelope for its contrast.](lastdate.png)

## One preparation was left out

Use $n+1$ orthonormal input dates and a common positive measurement $M(dy)$ with date label $g(y)\in\{0,\ldots,n-1\}$ and phase $\theta(y)$ in radians per step. Allow additional outputs. Use [64Y's scores](datepairs.md) $P_a,Q_a$ on the window starting at $a=0,1$. The correct date label is $j\bmod n$ in **both** windows. Score the phase with the actual separation of the pair. Put $r=1/\sqrt n$ and
$$
 D=(1+r-P_0-Q_0)+(1+r-P_1-Q_1).
$$
The held-out pair is $(|0\rangle+e^{i\phi}|n\rangle)/\sqrt2$ with $\phi$ uniform on four quarter turns. Its mean score $2\cos(\phi+n\theta)$ is
$$
 C_n=\Re\int e^{-in\theta(y)}\,M_{0n}(dy).
$$
Then
$$
 \boxed{D\ \ge\ \frac{r-r^2}{n}(1-C_n).} \tag{1}
$$
For $n=4$ this reads $C_4\ge1-16D$. The result needs no statistical independence of the date and angle labels. The [earlier uniqueness results](lastdate-protocol.md) concern fixed marginal observables. This comparison uses one shared measurement across two overlapping input sets with no prescribed effect matrices.

## A reflection explains the coefficient

Use the trace measure $\lambda(dy)=\operatorname{tr}M(dy)$ and the matrix density $M_y$. Rephase its columns by $e^{-ij\theta}$ and rows by the conjugate to obtain a positive matrix $B_y$. Its diagonal entries integrate to one. The real part of its integrated $(0,n)$ entry is $C_n$.

In window $a$, let $u_a$ be the unit vector constant on that window and zero outside, $I_a$ its coordinate projection and $e_{g,a}$ the basis vector with the indicated label there. The single-window deficit matrix is
$$
 L_a=(1+r)I_a-|u_a\rangle\langle u_a|-|e_{g,a}\rangle\langle e_{g,a}|.
$$
It is positive by the two-projection calculation. Keeping the phase convention across both windows gives
$$
 nD=\int\operatorname{tr}[(L_0+L_1)B_y]d\lambda(y).
$$
Swapping coordinates 0 and $n$ interchanges the windows and their matching labels. Their sum commutes with this reflection. Its one-dimensional antisymmetric space is spanned by $v=(e_0-e_n)/\sqrt2$. The eigenvalue is
$$
 (1+r)-1/n-\mathbf1_{g=0}\ \ge\ r-r^2.
$$
All symmetric contributions are nonnegative. Finally $\int\langle v,B_yv\rangle d\lambda=1-C_n$. This proves (1). At zero shortfall the corrected endpoint columns must agree in a square-root factorization, almost everywhere. In particular the endpoint labels have identical full distributions.

## Can the coefficient improve?

The following conventional isometry attains zero shortfall and gives a sharp local test. Choose $L>n$ phases $\theta_l=2\pi l/L$. Use analysis rows
$$
 A_{kl,j}=\frac{e^{ij\theta_l}}{\sqrt L}
 \frac{\mathbf1_{k=j\bmod n}+r}{\sqrt{2+2r}},\quad 0\le j\le n.
$$
Different columns are orthogonal by summing the phase roots. Restricting to either window gives the balanced [64Y](datepairs.md) scores. Taking only $L=n$ fails because the two endpoint columns coincide. The [failed control](lastdate-short.csv) has unit off-diagonal error for every tested size. The number of date guesses is not the number of optical outputs required.

Multiply the $k=0$ endpoint entries by $e^{i\beta}$ and $e^{-i\beta}$ respectively, leaving other entries unchanged. Orthogonality survives. Put $p=(1+r)/2$. The lost contrast is $p(1-\cos 2\beta)$. The first-order change of the rephased rows at zero is entirely antisymmetric and only occurs for $k=0$. The symmetric changes are of order $\beta^2$ and the initial rows lie in the kernel, so their penalty is $O(\beta^4)$. Thus $D/(1-C_n)$ tends to $(r-r^2)/n$. No larger linear coefficient works uniformly. At $n=4,\beta=.2$, $D=.00373752$ and $C_4=.940796$, compared with .940200 forced by (1).

This prediction does not determine the device. Different phase grids with $L>n$ give the same ideal scores and different angle histograms. The formula only uses probabilities of a common measurement. A coherent wave network with normalized output intensity gives those same means. Choosing one output in each launch remains an additional physical rule.

## Proposed test and failure mode

Use the [64X pulse](guessdate.md) with five delays spaced by $2\pi$ in the chosen units. For the two singles and two pair families plus the held-out pair, use 100,000 independent triggers each and randomize the order. Measure each full report including invalid ones. Give invalid scores zero and charge any departure from a complete common measurement to the independently bounded bias. Verify the temporal modes, source phase, gates, survival, detector reset and phase calibration. Blind the apparatus to which test is under way.

For the single registered statistic $\widehat X=(1-\widehat C_4)/16-\widehat D$, reject for $\widehat X>.035$ with total adverse bias at most .005. The five ranges have lengths $1,3,1,3,.25$, so the one-sided Hoeffding error is below .000127 plus calibration risk. A secret flag that adds $\pi/4$ to the reported angle only for the final pair flips perfect contrast to $-1$. This gives $X=.125$, missed rejection below $5.3\times10^{-32}$ under the specified conditions. The test cannot distinguish such a switch from failure of the other assumptions.

Run **python3 -B lastdate.py**, seed 64026. Explicit pair propagation agrees with both projection scores and the endpoint formula within $10^{-9}$ for sizes 2 through 16 in the table. The simulated excess was −.00091 for the ideal device, .00165 at $\beta=.2$ and .12211 for the switch. Samples can give signed estimates outside the physical mean range. No clipping or measured data were used.

A perfect clock dial now makes successive visits to the same place indistinguishable in the **whole record**. Can it also report the cycle number?
