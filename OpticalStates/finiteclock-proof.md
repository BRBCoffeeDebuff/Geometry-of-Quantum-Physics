# A relative interpolation bound for a finite list of phase controls

[Explanation](finiteclock.md) · [Literature and protocol](finiteclock-protocol.md) · [Reproduction](finiteclock-check.md)

## Claim

Use [46W's apparatus](randomstrength-proof.md), including its two distinct-column quarter-circle profiles with both axes, fixed isometries, total-sector conservation, positive moving fractions, mean cap $1+\delta$ across $d$ basis labels, and $s=.01$. Take the baseline and, on each row, strengths $x_n=.1n/N$, $1\le n\le N$, with $N$ divisible by ten. Put $e$ equal to the largest Choi failure at any of these comparisons including baseline. Define
$$
 \epsilon=4\sqrt{2de},\quad \theta=\arctan(10)/\pi,\quad
 K=4\cdot58^{1-\theta}(1275/N)^\theta,\quad \rho=2 e^s K(1+d).
$$
Here $e^s$ denotes the exponential. If $\rho<1$, the two estimates (1) of 46W hold with
$$
 B=\frac{s\delta+2 e^s K\, (N+5)\epsilon/1275}{1-\rho}. \tag{1}
$$
Thus at $\delta=e=0$ **a finite menu suffices exactly**, with only positive strengths. This is uniform over all the allowed devices at fixed finite $d$ and needs no maximum total. As always with these estimates the law concerns a uniformly sampled time during the undisturbed hold. Perfect probabilities are ideal mathematical data. For a uniform mixed setting test one may bound the worst shifted failure by $N$ times the pooled rate within a profile, a very loose conversion.

## 1. The error that controls curvature

Let $D$ be the nonnegative sector gap in [46W, Eq. (3)](randomstrength-proof.md), $D_j=\mathbb E_j D$ and $\bar D=d^{-1}\sum_j D_j$. Write $y=x/s$, $t=s\lambda$ and fix a row $r$. Remove the intended phase. In a sector of path $j$ the resulting overlap $w_j(y)$ is the ordered evolution with generator $iyR(u)$ between copies of $v$, where
$$
 R(u)=tY_r(u)-s c_{rj}I .
$$
For $t\le .1$ put $a=\int\langle R\rangle du$ and $M=\int\|R v\|^2du$. The sum of $M$ over the two rows is at most
$$
 (t-s)^2+2stL\le10D,\qquad L=1-c_j\cdot m
$$
by $\sum_rY_r^2\le I$ and the small-sector estimate. Also $\|R\|\le .1$. For $t>.1$ set $a=0$ by definition, dropping the whole first-order approximation. Now $\|R\|\le t\le50D$. The two cases give
$$
 \begin{aligned}
 |w_j(y)-1-iya| &\le e^{s c_{rj}\Im y}(5|y|^2+50|y|)D &&(\Im y\ge0),\\
 |w_j'(y)-ia| &\le200D &&(0\le y\le10).
 \end{aligned} \tag{2}
$$
For small sectors use the exact ordered remainder with two insertions of $R$ on the external vectors. A propagator on a segment of duration $\ell$ has norm at most $\exp(s c_{rj}\ell\Im y)$ after phase removal. This bounds the remainder by $|y|^2 M\exp(s c_{rj}\Im y)/2$. On the real segment, differentiating the middle propagator costs at most $.1$ by unitary Duhamel, so the derivative of the remainder costs at most $(2y+.1y^2)M/2\le150D$. For large sectors apply first-order Duhamel to $w_j-1$ and the ordinary unitary derivative bound. All sector averages exist by the first moment. In particular no second moment of the full device has been used.

## 2. Absorbing the unknown slope

Choose the zero label $k$ of the row, so the comparison residual from 46W is
$$
 f(sy)=e^{isyc_{rj}}g(y),\qquad g(y)=\mathbb E_j w_j(y)-\mathbb E_k w_k(y).
$$
For $j=k$ it vanishes. Otherwise put $H=D_j+D_k$ and $A=\mathbb E_j a-\mathbb E_k a$. Every sampled $|g(y_n)|$ is bounded by $\epsilon$ by the Choi estimate, and $g(0)=0$. Since $1$ is among the $y_n$, (2) gives $|A|\le\epsilon+55H$. Consequently
$$
 |g'(y)|\le\epsilon+255H\quad (0\le y\le10).
$$
A nearest node is within $5/N$ including the baseline. Therefore $|g|\le(1+5/N)\epsilon+1275H/N$ throughout this segment.

Consider the bounded analytic function $b(y)=f(sy)/(y+i)^2$. The phase outside $g$ cancels the possible exponential growth in (2), including for $k$ whose own exponent is zero. Thus in the closed upper half-plane
$$
 |b(y)|\le\frac{|y|(\epsilon+105H)+5|y|^2H}{1+|y|^2}
 \le\epsilon+58H .
$$
The derivative estimate on the segment gives the improved bound there since $|y+i|^2\ge1$. Apply the [two constants estimate](windowclock-proof.md) on $[0,10]$ as seen from $i$. For $P=H+(N+5)\epsilon/1275$ the global and segment bounds are at most $58P$ and $(1275/N)P$, respectively, using $N\ge 20$ which follows from $\rho<1$. We get
$$
 |f(is)|=4|b(i)|\le K\left[D_j+D_k+(N+5)\epsilon/1275\right]. \tag{3}
$$

## 3. Close the inequality

In 46W we used $\Re z_{rk}(is)\le1$ to bound the average of the sector cost $F$ from below. Apply the same comparison separately to each path with (3) in place of a constant error. Because $D_k\le d\bar D$ and $c_{rj}\le1$,
$$
 \bar D\le s\delta+2e^s K[(1+d)\bar D+(N+5)\epsilon/1275].
$$
Move the multiple of $\bar D$ to the left. This proves $\bar D\le B$ and hence (1) with the original final step of 46W. In particular for any finite $d$, choosing a large enough multiple of ten makes $\rho<1$. The bound uses the mean, the genuine control over the Hamiltonian and positivity in essential places. A decoder given the setting could simply synthesize the target. The proof also does not require that an independent source already emit an energy eigenstate. It tests storage and assumes the input and phase calibration.
