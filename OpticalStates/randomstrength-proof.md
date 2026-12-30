# An energy estimate from average optical failure

[Explanation](randomstrength.md) · [Sources](randomstrength-protocol.md) · [Checks](randomstrength-check.md)

## Setting and claim

Use the [46V device](shortmask-proof.md) and [46N optical test](arcaddress-proof.md). The ground-subtracted total $\lambda=H/E\ge0$ stays in invariant sectors during a fixed hold. At zero energy define the active fractions to vanish. In each sector the undisturbed moving fractions $X_k(u)$, in the interaction picture, commute at each time, are positive and sum to at most $I$. Different times need not commute. Use bounded measurable generators in each sector. The two profiles have distinct unit columns $c_j$ in the closed positive quadrant including both axes. Let
$$
 Y_r(u)=\sum_k c_{rk}X_k(u),\qquad
 U_r(x)=\mathcal T\exp\left(ix\lambda\int_0^1 Y_r(u)\,du\right).
$$
The same real target phase $x$ multiplies the whole profile on one launch. The reference comparison uses the ideal diagonal phases $e^{ixc_{rj}}$. Purified capture $V$ and readout $W$ are fixed, with no side channel from the setting. A failure includes loss. Use ordinary complex quantum dynamics and the Born rule.

Write $\mathbb E$ for uniform input label $j$, then sector weights in $V|j\rangle$ with normalized component $v$. Use $\bar X_j=\int_0^1\langle v|X_j(u)|v\rangle du$. Assume $\mathbb E\lambda\le1+\delta$, $\delta\ge0$. Let $e_0$ be baseline failure and $e_r$ the failure averaged with density $P_s(x)=s/[\pi(x^2+s^2)]$, $s=.01$. Put
$$
 \eta_r=2\sqrt{2d}(\sqrt{e_0}+\sqrt{e_r}),\quad
 B=s\delta+e^s\sum_r\eta_r,\quad \gamma=1-\max_{j\ne k}c_j\cdot c_k .
$$
Then
$$
 \boxed{\mathbb E|\lambda-1|\le(\sqrt{10 B}+50B)/s,\qquad
 \mathbb E[\lambda(1-\bar X_j)]\le52.5B/(s\gamma).} \tag{1}
$$
Thus the sum of absolute local errors in target units, including spill, averaged at a uniform inspection time is bounded by the first estimate plus twice the second, by the triangle inequality. This comparison uses undisturbed spectral distributions. It assigns no simultaneous values at different times. At zero error every basis path occupies its named receiver with one target unit almost everywhere. Orthogonal joint eigenspaces at almost every common time give the corresponding Born mixture on coherent inputs.

## What the instrument constrains

Let $z_{rj}(x)=\langle Vj|U_r(x)|Vj\rangle$, including the sector average. Choose a path $k$ with $c_{rk}=0$. For real $x$,
$$
 f_{rj}(x)=z_{rj}(x)-e^{ixc_{rj}}z_{rk}(x),\qquad
 |f_{rj}(x)|\le2\sqrt{2d}(\sqrt{e_0}+\sqrt{e_r(x)}).
$$
Indeed project the joint output for the entangled input onto the desired joint optical vector, normalizing the environment component. The distance to this product is at most $\sqrt{2e}$, hence each column differs by at most $\sqrt{2de}$. Use isometry to compare the inner products of each shifted and baseline column, then eliminate the common environment overlap using $k$. If success vanishes the bound is trivial. Thus the root mean square of $f$ is at most $\eta_r$.

For $\Im x>0$ the ordered propagators are analytic contractions by differentiating squared norm in $u$ and using the sector Dyson series. Morera and bounded convergence pass analyticity and real boundary continuity to sector averages. The half-plane Poisson formula, or the [known ordered integral](randomstrength-protocol.md), now gives
$$
 |z_{rj}(is)-e^{-s c_{rj}} z_{rk}(is)|\le\eta_r. \tag{2}
$$
The exponential factor must be inside the analytic function being averaged. No positivity of Fourier coefficients was used.

There is also a boundary energy identity. Suppress the row and label. For a finite first moment, the right derivative of $1-\Re z(ih)$ at $h=0$ is $\mathbb E_j[\lambda\int\langle Y\rangle du]$ by Duhamel and domination by $\lambda$. Apply Poisson then monotone convergence to $(1-\Re z(ih))/h$ to get
$$
 \mathbb E_j\left[\lambda\int\langle Y\rangle du\right]
 =\int_{\mathbb R}\|(U(x)-I)V|j\rangle\|^2\,\frac{dx}{2\pi x^2}.
$$
This is a weighted squared distance on the boundary as in [44W](lineclock-proof.md). Here the coordinate is a calibrated control strength, there detuning. This reconstruction uses analytic continuation. It does not identify the coordinate with physical propagation time or derive a holographic spacetime.

## Why the common budget forces the amount

In one sector write $c=c_j$, $t=s\lambda$, $m_r=\int\langle v|Y_r|v\rangle du$, $L=1-c\cdot m$, $a_r=\langle v|U_r(is)|v\rangle$. Then $1\ge L\ge\gamma(1-\bar X_j)$. Define
$$
 F=\sum_r c_r(1-e^{s c_r}\Re a_r),\qquad D=t-s-F .
$$
Equation (2) and $\Re z_{rk}(is)\le1$ give $\mathbb E F\ge-e^s\sum_r\eta_r$, hence $\mathbb E D\le B$. For stationary commuting storage $a_r$ is just an average of $e^{-tY_r}$. Jensen bounds it below by $e^{-t m_r}$, and the supporting line of the exponential gives $D\ge tL$. A stronger estimate valid also during motion is
$$
 D\ge
 \begin{cases}
 .1(t-s)^2+.4tL & 0\le t\le .1,\\
 .02t & t\ge .1 .
 \end{cases} \tag{3}
$$

**Small sectors.** Put $R_r=Y_r-c_rI$ and $\Delta=t-s$. Since $\sum_rY_r^2\le I$ by the joint simplex at each time,
$\sum_r\int\|R_rv\|^2du\le2L$. Expand the shifted propagator with generator $-tR_r$. After the linear term $-t(m_r-c_r)$ in its overlap, the absolute remainder is at most
$$
 \frac{e^t t^2}{2}\int\|R_rv\|^2du .
$$
Indeed the two outer insertions in the exact Duhamel remainder act on $v$, the intervening propagator has norm at most $e^t$, and the ordered triangle integral of the product of two norms is half the square of their integral. Hence
$$
 F\le \sum_r c_r(1-e^{-\Delta c_r})-tL
       +t|\Delta|e^s\sqrt{2L}+e^{s+t}t^2L .
$$
Here the third term bounds variation of the linear coefficient by Cauchy–Schwarz. Taylor's theorem and $\sum c_r^3\ge1/\sqrt2$ bound the first term by $\Delta-e^{-.1}\Delta^2/(2\sqrt2)$. The cross term is at most $.4tL+1.28t\Delta^2$. Substitution gives (3).

**Large sectors.** Let $\psi$ evolve from $v$ with generator $-tY_r$. Cauchy–Schwarz and the integrated decay of its norm give
$$
 1-\Re a_r\le\sqrt{t m_r(1-\|\psi(1)\|^2)/2}.
$$
Using $\|\psi(1)\|\ge|\Re a_r|$ yields $1-\Re a_r\le t m_r/(1+t m_r/2)$. The right side is concave in $m_r$. With weights $c_r/\sum c_r$, $c\cdot m\le1$ and $\sum c_r\le\sqrt2$, this implies
$$
 F\le e^s t/(1+t/(2\sqrt2))-s .
$$
For $t\ge .1$ the multiplier is at most $.98$. This proves (3).

Apply Cauchy–Schwarz to $|t-s|$ on the first region and bound it by $t$ on the second. Similarly bound $tL$ by $2.5D$ or $50D$ respectively. This proves (1), with deliberately loose constants. No second moment or discrete energy spectrum was required. The mean budget, conserved sectors and calibrated phase-to-energy conversion remain physical assumptions.
