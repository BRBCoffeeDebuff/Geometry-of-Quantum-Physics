# 82Z · When a single correction suffices

[Index](README.md) · [Prior work and test design](brighter-protocol.md) · [Program](brighter.py) · [Data](brighter-data.csv) · [High precision](brighter-checks.csv) · [Dim signals](brighter-dim.csv) · [Replay](README.md#replay)

There is a simpler way to read the [qubit we kept](the-price-of-forgetting.md). The receiver already knows the total photon number when it has to give an answer. It can tell how far that number falls short of the point where it could always rule out a phase correctly. **Move one measurement weight in proportion to that shortfall.** In the bright-reference limit this one adjustment recovers the entire leading accuracy of the optimized reading.

Why does that work? Only pulses with unusually few total photons can cause a mistake. Among those, the probability falls quickly as the count falls further. The important cases end just short of perfect exclusion. This means we only need to understand how the best reading changes close to one boundary.

![For a signal mean of one half and equal portions, the original reading keeps a substantial relative penalty. One correction and full optimization approach the same leading coefficient.](brighter.png)

| Mean reference photons | Original relative penalty | One correction | Optimized | Leading prediction for the last two |
|---:|---:|---:|---:|---:|
| 64 | 37.44% | 1.602% | 1.015% | 5.131% |
| 256 | 51.08% | 0.672% | 0.513% | 1.283% |
| 4,096 | 64.60% | 0.0720% | 0.0688% | 0.0802% |
| 16,384 | 66.18% | 0.0194% | 0.0192% | 0.0200% |

The denominator here is the **joint detector's own error probability**. The expansion is a poor numerical approximation at 64, where the [full sum](fullpulse.md) is preferable. At 16,384 even the joint error is only about $5\times10^{-30}$. The strong-reference limit answers a mathematical question. Waiting for those mistakes to measure the difference would be impractical.

## The result and its assumptions

Use three equally likely signal phases, one same-frequency coherent reference, no other phase standard and a compulsory exclusion on every launch. The mean photon numbers are $\mu,R$. Split both rails in the same fixed proportions $f,1-f$ with $0<f<1$. Keep the [82W two-level early instrument](twokept.md), its ordinary data and either fixed choice of root. As in [82Y](fullpulse.md), invariant controls within each number sector are free. Denote by $J$ the error of a joint receiver and by $Q$ the error with this early operation and an optimal final reading.

For fixed $\mu>\mu_* = 2\log(2)/3$,

$$
\boxed{\displaystyle \frac{Q}{J}=1+
 \frac{3\mu}{R}\,K_f\,\frac{S_3(\alpha)}{S_2(\alpha)}+O(R^{-2}).}
\tag{1}
$$

The corrected reading below has the same expansion. The coefficient is bounded above and away from zero for each fixed design. The best possible two-level receiver, including other early operations, lies between $J$ and $Q$, so it too has ratio tending to one. We make no claim that the coefficient is optimal over early devices. [Exact equality can still be impossible](lastphoton.md).

All quantities are dimensionless. Set $\omega=e^{2\pi i/3}$, $t=R+\mu$, $z=1+(\mu/t)(\omega-1)$, $\lambda=-\log|z|$, $\nu=\log(2)/\lambda$, $L=\lceil\nu\rceil-1$ and $\alpha=\nu-L\in(0,1]$. Define

$$
 h=\mu_*/\mu,\quad S_j(\alpha)=\sum_{k\ge0} h^k(k+\alpha)^j,\quad
 \theta_*=\log(2)/\sqrt3,\quad \beta=(1+\cos(3\theta_*))/4.
$$

Compute $a_f$ by using the early weight formula of 82W at the limiting early overlap $2^{-f}e^{if\theta_*}$. Specifically, for overlap $g_e$ put

$$
 A=|g_e|^2-\tfrac14,\quad B_e=\tfrac12-|g_e|^2+2\Re g_e^3,\quad
 y=\frac{2A}{B_e+\sqrt{B_e^2-4A^2}},\quad a=\frac{y}{y+2},\quad b=\frac{1-a}{2}.
$$

Replace $y$ by its reciprocal before computing $a$ for the other root. Evaluate the following expressions at the limiting $a=a_f$, $b=b_f$,

$$
 K_f=\frac{(a-b)^2(1-4b\beta)}{8ab\beta},\qquad
 C_f=\frac{2(a-b)^2}{ab}.
$$

The uncorrected reading has error divided by $J$ tending to $1+C_f$. For equal portions and the primary root, $K_f=0.05752465$ and $C_f=0.66789895$.

## The one correction

Read total early and late counts $n,m$ across the two rails. Use the original exact rules for $n<2$ or $N=n+m>L$. Otherwise use $g_e=z^n$ for $a,b$, set $g=z^N$ and $x=4|g|^2-1>0$. To read out the qubit and late light, use

$$
 u=\operatorname{clip}\big(a-xb(b-a),\,a/2,\,(1+a)/2\big),\qquad
 P=\mathrm{diag}(u,c,c),\quad c=(1-u)/2 .
$$

The clipping just makes every setting physical away from the expansion region. The old choice was $u=a$. For the final Gram $G$ below, take the signed square root of $\sqrt P\,G\sqrt P$ with only the largest root positive. Multiply it on the right by $P^{-1/2}$ to get the array of amplitudes for the three reports. Its Gram is $G$, so a measurement on the occupied span implements it. Undo the label shift in the classical flag. No late information enters the initial choice of $a$.

## Proof near the threshold

Write $v=(a,b,b)$. After accounting for the flag, the prior-weighted candidate Gram has $G_{ii}=(1-v_i)/2$ and $G_{ij}=v_k g$ on cyclic triples with conjugate reverse entries. By [82X](weightspectrum.md) and interchange-conjugation symmetry, the optimum over final measurements is the minimum over $u$ of $d^2$, where $d=s_1-s_2-s_3$ and $s_1\ge s_2\ge s_3$ are the eigenvalue square roots of $M=\sqrt P G\sqrt P$. Here $d>0$ for $x>0$ by [82Y](fullpulse.md).

The key identity is a factored difference of squares. Write $T=\mathrm{tr}M$, $H=\sqrt{\det M}$, $U=2ab+b^2$, $V=ab^2$, $B=1/4+2\Re g^3$. Direct expansion gives

$$
\begin{aligned}
 D&=2\mathrm{tr}(M^2)-T^2=d(8H+2Td-d^3)\\
  &=(u-a)^2/4+x(2ucb^2+c^2a^2),\\
 T&=ub+c(1+a)/2,\qquad
 H=c\sqrt{u\det G},\qquad
 \det G=VB-x(U-3V)/8 .
\end{aligned}
\tag{2}
$$

Indeed $D$ is the product of the signed gap and the three positive factors $s_1+s_2+s_3$, $s_1+s_2-s_3$, $s_1-s_2+s_3$. At $x=0$ the only zero is $u=a$. There $H=V\sqrt B>0$ near the limiting phase. Thus $d$ is analytic locally by (2) and the minimum occurs near $a$ by compactness. At the boundary $d_{uu}=1/(16V\sqrt B)>0$, so the stationary point depends smoothly on $x$. The estimates hold uniformly on compact interior neighborhoods of the limiting weights and phase.

For clarity denote by $d_J$ the gap for the uniform triple $a=u=1/3$, so that the joint error at this total is $j_N=d_J^2$. With $u=a$, (2) becomes

$$
 x=d\left[8\sqrt{B-x(U/V-3)/8}+2(U/V)d-d^3/V\right].
$$

Thus $d=x/(8\sqrt B)+O(x^2)$ independent of imbalance to first order. Subtracting the uniform expansion gives

$$
 \frac{d(a)^2}{j_N}=1+\frac{x(U/V-9)}{16B}+O(x^2).
$$

Here $B$ is evaluated at the actual $g$, so its common first-order change cancels. For $\delta=u-a=O(x)$, expanding (2) at fixed $g$ gives

$$
 \frac{d(a+\delta)}{d(a)}
 =1+\tfrac12(1/a-1/b)\delta+\frac{\delta^2}{4xV}+O(x^2).
$$

The linear coefficient comes from the log derivative of $2ucb^2+c^2a^2$ minus that of $c\sqrt u$. Minimizing this expansion, or differentiating (2), gives $\delta_*=-xb(b-a)+O(x^2)$. The relative squared cost drops by $x(a-b)^2/(2a)+O(x^2)$. Since $U/V-9=2(a-b)^2/(ab)$, the resulting linear coefficient is $K_f$ with $a,b,\beta$ replaced by the local $a,b,B$.

**Weights and actual measurements differ.** Let $s_i'$ denote the signed-root scores of [82Y](fullpulse.md), with $s_1'=s_2'$ for the two exchanged labels. Their weighted mean is $d$, and $\partial_u d=(s_0'-s_1')/2$. The physical reading costs their weighted second moment,

$$
 d^2+4u(1-u)(\partial_u d)^2 .
$$

At the corrected weight $\partial_u d=O(x^2)$, so the extra cost is $O(x^4)$. At the original weight $\partial_u d/d=(1/a-1/b)/2+O(x)$. This explains the nonvanishing limit $C_f$ despite the good leading *spectral* estimate at that same weight.

## Proof after averaging over every launch

Given $N$ the early count is binomial with parameters $N,f$. Only $N\le L$ can contribute. Use $\Pr_t(L)$, the Poisson mass at $L$ with mean $t$, as the unit of probability. For $N=L-k$ the scaled mass is

$$
 w_k=\prod_{j=0}^{k-1}(L-j)/t,\qquad 0\le k\le L .
$$

Since $\lambda=3\mu/(2R)+O(R^{-2})$, $L/t=h+O(1/R)$ and $h<1$. Choose $h<\rho<1$. Then $w_k\le\rho^k$ for large $R$. Telescoping the product gives $|w_k-h^k|\le C (k+1)^2\rho^{k-1}/R$. The whole tail $k>\epsilon R$ is exponentially small even compared with the scaled error, which will be of order $R^{-2}$.

For $0\le k\le\epsilon R$, with $\epsilon$ sufficiently small, the event $|n-fN|>\epsilon R$ also has exponentially small probability by the binomial tail bound. Else $g_e$ stays in a compact neighborhood of its stated limit. The limiting early Gram has all three positive residues because the binomial signal count tends to a Poisson variable of mean $f\mu_*>0$. Its overlap magnitude is strictly between $1/2$ and 1, giving $B_e>2A>0$ and smooth distinct roots. At the final threshold $\arg g=\theta_*+O((k+1)/R)$. Taylor expansion in $n/R$ about $fN/R$ changes any of the smooth coefficients in the conditional mean by $O(1/R)$ from the variance, since the first centered moment vanishes. Their values there differ from their limits by $O((k+1)/R)$. The omitted events cost at most their probability.

Consequently $x=3\mu(k+\alpha)/R+O((k+1)^2/R^2)$ and $j_N=x^2/(64B)+O(x^3)$. Summing the polynomial remainders against the geometric bound yields

$$
\begin{aligned}
 J/\Pr_t(L)&=\frac{(3\mu)^2}{64\beta R^2} S_2(\alpha)+O(R^{-3}),\\
 (Q-J)/\Pr_t(L)&=\frac{(3\mu)^3}{64\beta R^3}K_f S_3(\alpha)+O(R^{-4}).
\end{aligned}
$$

The $k=1$ term bounds $S_2$ away from zero even if $L$ is nearly at threshold. Division proves (1), with the same reasoning for both explicit readings. In particular the rounding parameter cannot simply be held fixed as $R$ varies.

## What breaks

**Let the last portion shrink.** At $n=N$ the Gram has rank two. For the smaller root near threshold $a=x/(8\beta)+o(x)$. Since $H=0$, the derivative of $D$ at $u=0$ is $x(1/4-1/(16\beta))+o(x)>0$. Also $D=O(x^2)$ there, $T\to1/4$, and the one-sided derivative of $d^2$ has the same positive sign by (2). Convexity puts the exact optimum at zero. The first unconstrained search failed, and extrapolating the interior answer also fails. Here $d^2\sim a^2/2$ and $d^2/j_N\to1/(2\beta)=1.468612\ldots$. For example take $f=1-R^{-2}$. At each fixed $k$ the conditional probability of an empty last portion tends to one. Keeping finitely many such terms and then increasing their number gives a lower limit at least $1/(2\beta)$ for the ratio. This is a failure of uniformity for the specified early operation. If promised all light in advance one could instead perform the optimal measurement immediately.

**Keep the signal below threshold.** For $0<\mu<\mu_*$ the typical total now has limiting overlap $g=\exp(\mu(\omega-1))$ with $|g|>1/2$. The limiting early overlap is $\exp(f\mu(\omega-1))$. The costs converge to those of these fixed Grams by concentration and continuity. At signal mean 0.25 and equal portions the limiting relative excess is about 1.397%.

In fact equality is impossible for this fixed device throughout that open range. Write the unweighted joint optimal amplitude matrix as the circulant Hermitian signed root with diagonal $l>0$ and forward entries $w$. All residues are positive, so the [triangle equality argument](lastphoton.md#first-pin-down-the-optimal-answers) fixes this reading up to refinements. It gives $l^2+2|w|^2=1$, $2lw+\bar w^2=g$, and $l^2<1/3$. For a fixed flag to refine the same reading one must have $G=H_0^\dagger \mathrm{diag}(r)H_0$ with $H_0$ this amplitude matrix, $r_i\ge0$, $\sum r_i=1$. Subtract entries at different indices. The diagonal equations give $(l^2-|w|^2)(r_i-r_j)=-(v_i-v_j)/2$. The cyclic off-diagonal equations give $(\bar w^2-lw)(r_i-r_j)=g(v_i-v_j)$. Since $v$ is nonuniform these imply $w=lg$. This is impossible because $|w|>l$ while $|g|<1$. This argument concerns the specified compression. It does not give a universal lower bound on all two-level devices. The critical case $\mu=\mu_*$ needs a separate averaging scale.

## Independent checks and physical meaning

Run `python3 LocalExchange/brighter.py` in the [replay environment](README.md#replay). No random trials. The [full sums](brighter-data.csv) condition on the total and use binomial probabilities. The code solves (2) and its stationarity equation, checks derivatives by diagonalizing the weighted matrices, and falls back to direct bisection on exceptional cases. A convex tangent bounds the minimum from below and the squared diagonal gives an achieved rate. Their numerical widths divided by the joint error are below $10^{-8}$. Omitted totals use a geometric bound and conditional tails use Hoeffding's inequality. Together they cost less than $10^{-10}$ of the joint error for every row. Roundoff is outside those analytic tail bounds. The earlier two-count calculations at 64 and 256 agree to better than $10^{-10}$ absolute.

The [70-digit checks](brighter-checks.csv) independently diagonalize the weighted Gram, use its actual measurement entries, test the one-sided derivative on rank-two cases and extend to $R=10^{10}$. The [dim-signal limits](brighter-dim.csv) test an excluded regime. No parameters were fitted. At $R=16{,}384$ the primary relative penalty is 0.00019171 versus the leading prediction 0.00020043. The stronger signal $\mu=0.75$ with $f=0.75$ and the reciprocal early root gives 0.00045769 versus 0.00045931.

The [all-launch test at moderate power](fullpulse.md) is still the relevant experimental comparison. No feasible sample at the stated calibration can separate relative errors on an exponentially small baseline. One can instead prepare fixed total counts just below threshold to test the meter, declaring them before any outcomes. That changes the source and cannot verify the Poisson average by itself.

**Assessment.** A single explicit adjustment replaces an optimization at leading order. All conclusions concern a receiver that starts with photon sectors and standard quantum probabilities. The extremum here is over measurements, not flight times. A useful next question is whether retaining every perfectly excludable sector already forces the form of the early compression.
