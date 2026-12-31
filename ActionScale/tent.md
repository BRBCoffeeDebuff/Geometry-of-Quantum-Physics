# 33M · Too sharp for the source

[Research index](README.md) · [Predeclared shapes and literature](tent-protocol.md) · [What the recorder is asked to do](retain.md)

Can we make the conflict between two readings easy enough to see? Try two triangular peaks in the action coordinate, with a dip to zero at the early deadline. Bring the tips closer to the dip. All seven shapes carry the same action.

**None of the seven passes both tests.** The first four leave too little guaranteed separation. The other three would require a larger peak field than the assigned source permits. This rules out the tested designs at the stated tolerances. It does not rule out shapes between the seven choices or a different reading strategy.

![Bringing the peaks closer together improves the calculated gap but the required field exceeds the allowed maximum for the last three cases.](tent.png)

For the primary choice with peaks at $\pm1/16$, one of the two normalized responses must fall short of the ideal classical value by at least **1.328%**. The measurement needs **1.4%** to cover errors in either direction. The next choice at $\pm1/32$ gives at least **1.575%**, but the unit template needs a peak field of 6.64 against the cap of 6. The source has enough total energy in both cases. It would need to deliver that energy too quickly in the second.

The [original design](retain.md) uses 315,178 launches per sign, independent vacuum calibration, unit-variance Gaussian readouts and simultaneous .007 normalized response accuracy at 99% coverage. For the primary shape, reject the one-copy quantum model if both normalized responses exceed .99372. An ideal classical recorder could give 1 on both, yet adverse errors can bring the observed value down to .993. Increasing the peak field or adjusting the test after seeing these numbers would change the comparison. There are no experimental observations.

One assumption deserves a separate test. We insisted that the coordinate return to zero between the two parts. The clock alone already distinguishes the two intervals.

## Derivation and independent replay

Set pulse time $\tau=1$ and $\hbar=1$. Write $g_a(x)=\sqrt3\min(x/a,(1-x)/(1-a))$ on $0<x<1$, zero elsewhere, for $0<a\le1/2$. Its squared norm is $a+(1-a)=1$. Use $q_a(t)=g_a(|t|)/\sqrt2$ as the unit template and $\theta q_a$ at $\theta=\pm.5$. The energy and peak caps apply to the template before amplitude scaling. Energy is measured in $\hbar/\tau$ and the signed field in $\sqrt\hbar/\tau$.

The off-diagonal phase overlap is
$$
d=\frac1\pi\int_0^1\int_0^1\frac{g_a(x)g_a(y)}{x+y}\,dx\,dy
=\frac1{6\pi}\sum_{ij}m_i m_j(s_i+s_j)^3\log(s_i+s_j)
$$
with $s=(0,a,1)$ and $m=\sqrt3(1/a,-1/[a(1-a)],1/(1-a))$ the slope jumps. Use zero for powers times $\log0$ by continuity. The fourth derivative of $z^3\log z/6$ is $1/z$. Integrating twice by parts in each variable gives the sum, or first shift the kernel by a positive infinitesimal to avoid the corner. For balanced lobes the [two-angle bound](retain-proof.md) has $c=d/\sqrt2$, hence $\min(r_1,r_2)\le\cos(\arcsin(c)/2)$. The response deficit used in the plot is a lower bound on the shortfall, not an assertion of simultaneous attainability.

The signed source is the causal half derivative of $q_a$. For slope jumps $C_i$ at $t_i=(-1,-a,0,a,1)$ use
$$
C=\sqrt{3/2}\left(\frac1{1-a},-\frac1{a(1-a)},\frac2a,-\frac1{a(1-a)},\frac1{1-a}\right),
\quad v(t)=\frac2{\sqrt\pi}\sum_i C_i\sqrt{(t-t_i)_+}.
$$
This comes from integrating the piecewise constant derivative with the kernel of 33H. The sign of $v'$ on the four intervals is successively positive, negative, positive and negative. On the second interval the second term dominates the first. On the third $2/a\ge1/[a(1-a)]$ and the newest term dominates the negative one. On the fourth use convexity of $x^{-1/2}$ on the pair $t-a,t+a$ to bound the negative terms by $-2/[a(1-a)\sqrt t]$ after removing common factors. Their sum with the central positive term dominates the first term. Beyond 1,
$$
v(t)=-\frac1{2\sqrt\pi}\int_{-1}^1 q_a(s)(t-s)^{-3/2}\,ds
$$
is negative and increasing. Thus the exact peak occurs at a knot. In particular $v(0)=\sqrt{6/\pi}(1-a^{-1/2})/(1-a)$ diverges as the dip narrows.

The energy is $\int|\omega||\widehat q_a|^2d\omega/(2\pi)$. Using the same spectral kernel as [33K](overlap-proof.md), it equals
$$
E=\frac1{2\pi}\sum_{ij} C_i C_j(t_i-t_j)^2\log|t_i-t_j|.
$$
For this expression the affine terms cancel since $\sum C_i=\sum t_iC_i=0$. The [solver](tent.py) independently integrates $v^2$ between knots and through infinity using reciprocal time and a convergent far-tail series. It also integrates the unsimplified two-variable overlap. All seven comparisons agree within $10^{-5}$. The [midpoint grids](tent-grid.csv) expose missed peaks on coarse meshes. At 2,048 samples the worst absolute overlap discrepancy is below $3.2\times10^{-6}$ and the numerical squared norm differs from one by less than $8\times10^{-6}$. After time 12 the primary pulse still carries .0171% of its energy. Truncation can change the DC integral and hence the action. Low tail energy alone does not justify dropping it.

[All designs](tent-data.csv) · [Parabolic reference](tent-reference.csv) · [Source traces](tent-wave.csv) · [Plot](tent_plot.py) · [Replay](README.md#replay)
