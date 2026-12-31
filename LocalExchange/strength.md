# 62E · How two conserved quantities limit a split wave

[Index](README.md) · [Prior work and test design](strength-protocol.md) · [Program](strength.py) · [Data](strength-data.csv) · [Optimization](strength-minima.csv) · [Controls](strength-tests.csv) · [Random tests](strength-random.csv) · [Approach](strength-turns.csv) · [Replay](README.md#replay)

Launch a wave at the center of the three-mode junction. Suppose 64% reaches the entrance with the same bare energy, 16% reaches the higher entrance and 20% remains at the center. How strong must the two links be together?

Conserving the mean energy of the full junction gives a lower bound of 0.20 times the energy splitting. **Conserving the second moment as well raises that to about 0.318.** The bound applies however long we wait, even if the junction was never tuned to minimize unwanted transfers. It can be approached as closely as desired in this model. For some target pairs no finite duration works at the exact limiting strength.

![The two-moment limit rules out a weak contact allowed by the mean. An example of approaching an unattainable coupling strength by waiting longer.](strength.png)

The same geometry explains an obstruction. At a nonzero splitting, the center cannot drain completely while placing any positive fraction at the higher entrance. The amplitude remaining at the center contributes to the interaction energy needed to balance the transfer.

## Sharp strength bound

Use the [62D junction](late.md#statement) with splitting $\delta>0$, couplings $\delta g,\delta h$, and duration in units of $\hbar/\delta$. Subtract a common energy. The constant dimensionless Hamiltonian is
$$
H=\begin{pmatrix}0&0&g\\0&1&h\\g&h&0\end{pmatrix},
\qquad K=\sqrt{g^2+h^2}.
$$
Independent rephasings of the entrances make both links real and nonnegative. Start at the center $e_3$. Let $a,b$ be the respective entrance probabilities, $c=\sqrt{1-a-b}$ the remaining amplitude magnitude. Assume $a,b,c>0$. The following is the **infimum** of $K$ over all such static contacts and positive durations giving $a,b$ exactly.
$$
\boxed{K_*^2=\frac{b^2/(4c^2)+ab/(1+c)^2}{a+b}
=\frac{b}{(1+c)^2}+\frac{b^2(1+3c)}{4c^2(1+c)^3}.}
$$
The second form shows monotonic increase in both probabilities. The limit is unchanged if we also insist on the reciprocal minimum cross probability in [62C](failed.md).

### Proof from two conserved moments

Remove a scalar phase and write the output as $(z_1,z_2,-c)$ with $|z_1|^2=a$, $|z_2|^2=b$. Put $x=gz_1$, $y=hz_2$, $X=\operatorname{Re} x$, $Y=\operatorname{Im}(x+y)$, $d=a+b$. The initial expectations of $H$ and $H^2$ are zero and $K^2$. Since $H$ commutes with its exponential they stay so. The first gives
$$
\operatorname{Re}(x+y)=M=b/(2c).
$$
By itself this yields $K\ge M/\sqrt d$. If $c=0$ the original equation $b-2c\operatorname{Re}(x+y)=0$ forces $b=0$.

For the second moment take the squared length of $(-cg,z_2-ch,x+y)$. Rearrangement gives
$$
dK^2=2cX+M^2+Y^2 .
$$
Use the exact two-coordinate identity
$$
dK^2=d\left(\frac{|x|^2}{a}+\frac{|y|^2}{b}\right)
=|x+y|^2+\frac{|bx-ay|^2}{ab}.
$$
Eliminating $K$ gives $(dX-aM)^2\le 2abcX$. The two roots of the corresponding equality are $ab/[2c(1+c)^2]$ and $ab/[2c(1-c)^2]$. Therefore $2cX\ge ab/(1+c)^2$. Dropping $Y^2$ now gives the bound. No observation of entrance-to-entrance transmission and no probability rule for discrete energy payments entered this algebra. Complex classical amplitudes give the identical result for normalized intensities.

### Why this cannot be improved

Use $u,v,r,L$ and the phased reflection construction in [62D](late.md#a-family-of-commuting-targets). Its squared coupling is
$$
K(s)^2=L^2u^2+(1+L)^2v^2+r s^2=K_*^2+r s^2 .
$$
By the [interval argument](late.md#why-there-is-an-exact-time), every open interval of positive $s$, however close to zero, contains a value attaining both probabilities and the reciprocal cross minimum at some finite time. This is stronger than finding approximate output probabilities. It leaves the required duration unrestricted.

### When does the weakest contact itself work?

Equality requires $Y=0$ and the lower root for $X$. The dropped imaginary part of $bx-ay$ must vanish as well. Thus both $x,y$ are real and positive, fixing $g=Lu$, $h=(1+L)v$ and the output $(\sqrt a,\sqrt b,-c)$ up to a common phase. It is exactly $S e_3$ for the [62D reflection](late.md#a-family-of-commuting-targets) at $s=0$.

The vector $w=(u,v,-1)^T$ is an eigenvector with eigenvalue $-L$, the lowest eigenvalue. There is exactly one negative eigenvalue since the determinant is $-g^2<0$ and the trace is positive. No eigenvector has zero center coordinate, since the two entrance energies differ and both links are nonzero. Consequently the initial center overlaps every eigenvector. The reflection reverses the sign of the lowest eigenvector alone. To realize its action on the center the two gaps from the lowest eigenvalue must each accumulate an **odd** multiple of $\pi$ at the same time. Equivalently, the ratio of the two gaps in lowest terms must be odd over odd. This condition is sufficient too.

| Squared couplings $(g^2,h^2)$ | Ordered eigenvalues | Gaps in common units | Outcome at the lower limit |
|---|---|---|---|
| $(7/108,5/27)$ | $-1/3,1/6,7/6$ | 1 and 3 | $t=2\pi$ works |
| $(119/675,88/675)$ | $-7/15,1/3,17/15$ | 1 and 2 | No time works |

These are exact rational examples by substitution into the characteristic polynomial. In the second case approaching the infimum with exact probabilities requires unbounded times. A bounded subsequence would have a convergent subsequence of times and couplings giving equality by continuity, a contradiction. [One sequence](strength-turns.csv) reduces the strength excess from 0.02849 to 0.000138 as the selected time increases from about 40 to 7,392. There is no optimality claim for that sequence's durations.

**Exceptions.** With $a=0$ the isolated higher entrance and center give the ordinary detuned two-mode minimum $K=\sqrt{b/(1-b)}/2$ for $0<b<1$, reached with $g=0$. With $b=0$ a resonant pair can reach any $a$ with arbitrarily small positive strength and enough time. With zero split the choice of units fails. Equal links can empty the center into two equal populations then. Time-dependent controls, a direct entrance link, damping and additional modes all require different arguments.

## Independent checks and finite test

[Code](strength.py), seed 620507, checks 1,800 direct propagations at three coupling scales, with [moment residuals](strength-random.csv) below $6\times10^{-13}$ after normalization. The minimum sampled slack is positive. [Independent optimization](strength-minima.csv) enforces the two moment constraints on arbitrary phases and links from twelve randomized starts per case. At least nine converged for each case. The best feasible results agree within $10^{-7}$. This optimization tests a necessary constraint only. The time construction supplies sufficiency. [Exact controls](strength-tests.csv) include a disconnected link and a changed diagonal. The [curves](strength-data.csv) are deterministic. Generate the [62D inputs](late.py) first.

For 50,000 independent center launches, report both entrance frequencies, the central remainder and any losses per launch. Suppose the nominal entrance rates are 0.64 and 0.16. Allow absolute bias 0.005 per rate and simultaneous sampling radii 0.01. The probability of any sampling miss is at most $4e^{-10}<0.000182$. With the lower endpoints 0.625 and 0.145 the conservative requirement is $K\ge0.28886$. This excludes a certified upper limit of 0.27. For other data insert both nonnegative lower endpoints and reject only if their requirement exceeds the independent ceiling. Check positivity, conservation and the probability simplex first. Use separate spectroscopy and calibrated bounds on omitted couplings, detuning, time variation and readout loss. Add any calibration confidence failure separately. The named rates are hypothetical. There has been no measurement.

**Decision.** Two conserved quantities give a simpler bound than optimizing an interference experiment. The equality question still needs phase geometry and, occasionally, an arbitrarily long wait. All strengths scale with the supplied splitting. The proof explains neither the origin of this scale nor how a detector chooses and keeps a particular record.
