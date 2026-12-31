# 39G · A sharp four-rate bound

[Reader](reference.md) · [Design](reference-protocol.md) · [Checks](reference-check.md)

## First maximize over the instrument

**Assumptions.** On each use prepare one common mode and independently average its phase uniformly. With a fixed binary effect $0\le E\le I$ define $r_n=\langle n|E|n\rangle$. No monotonicity, zero background, or other calibration of $E$ is required. The separately switched monitor is the projector onto $n\ge3$. A coherent mixture is any probability measure on coherent amplitudes. Random phase erases off-diagonal terms and keeps the number law $p_n(u)=e^{-u}u^n/n!$ for each coherent component of mean $u$. [References](reference-protocol.md) give both steps.

Use the dimensionless score $S=R_U-M_U-tR_v-R_0$, where $U$ denotes unknown, $v$ the coherent reference mean and $0$ vacuum. For fixed $E$ this is an average over single intensities, since the subtracted constants are the same in every term. We can bound it pointwise and take the supremum over both $u$ and $E$ in either order. All series converge absolutely. The coefficient of $r_0$ is $p_0(u)-tp_0(v)-1\le0$ for $t\ge0$. Every other coefficient is $p_n(u)-tp_n(v)$. Maximizing each over $[0,1]$ is physically feasible because the diagonal operator with the chosen entries is an effect. Write $[x]_+=\max(0,x)$. The exact optimum at each $u$ is
$$
B(u)=L(u)-\sum_{n\ge3}\min\{p_n(u),t p_n(v)\},\qquad
L(u)=\sum_{n=1,2}[p_n(u)-t p_n(v)]_+.
$$

**Failed shortcut.** Discarding the sum gives a valid upper bound. Calling it sharp incorrectly lets the same receiver both avoid reference hits and cancel every monitor warning at the same number. The independent linear program rejected this proposed equality. In fact, the sum is strictly positive for every $u,t,v>0$.

## Then maximize over the input

**Theorem.** At $v=1,t=4/5$ the largest possible coherent-mixture score is
$$
C=(1+\sqrt2)e^{-\sqrt2}-\tfrac45(1-e^{-1})=0.081239270448\ldots .
$$

* The maximum of $L$ is the largest of zero and three possibilities. Keeping only one gives $(1-t)/e$. Keeping only two gives $2e^{-2}-t/(2e)$. Keeping both gives $(1+\sqrt2)e^{-\sqrt2}-3t/(2e)$, the largest at these settings. These follow by differentiating $p_1,p_2,p_1+p_2$, whose maxima occur at $1,2,\sqrt2$ respectively. Maximizing over subsets commutes with maximizing over $u$.
* For $1\le u\le3$ every $p_n(u)$ with $n\ge3$ increases from its value at one, so the correction is exactly $t(1-5/(2e))$. At $\sqrt2$ both low coefficients are positive. The resulting maximum is $C$, attained by $r_0=0$ and $r_n=1$ for all $n\ge1$.
* For $u\ge3$ the one term vanishes and the two term is at most $9e^{-3}/2-t/(2e)<0.077<C$.
* For $0\le u\le1$, if at most one low coefficient is positive then $L\le\max(0.2/e,0.1/e)<0.074$. If both are positive then $u>0.8$ since $p_2(0.8)<t p_2(1)$. The cost at number three alone is at least $\min(p_3(0.8),t p_3(1))>0.038$. Thus $B\le0.3/e-0.038<0.073$. This covers the endpoints including vacuum.

The numerical comparisons here have slack. For instance one can enclose $e^{-x}$ for $0\le x\le5$ by the degree 24 Taylor polynomial with absolute remainder at most $5^{25}/25!$ and use $1.41421356<\sqrt2<1.41421357$.

## Diagnostic settings

For $v=1,t=1$ both low terms vanish below one. For $1\le u\le5$, $p_3(u)\ge p_3(1)$ by unimodality and the endpoint values, so $p_n(u)\ge p_n(1)$ for $n\ge3$. Only the two term can help, with maximum at two. Above five both low terms vanish. This gives $2e^{-2}-1+2/e$ at two with the filter accepting $n\ge2$. With monitor threshold two instead, the only low term is $[p_1(u)-p_1(1)]_+=0$, so zero is sharp. With $t=0$ the correction vanishes and the unrestricted two-term maximum is exact.

For $v=1/2,t=0.8$ the same argument on $[v,3]$ subtracts $t\Pr_v(n\ge3)$ from the maximum of $L$. The largest subset is both, giving $C_v=(1+\sqrt2)e^{-\sqrt2}-t(1-e^{-v})>0.272$. Below $v$ we have $L\le(1-t)(p_1(v)+p_2(v))<0.076$. Above three the first coefficient is negative, and $L\le p_2(3)<0.225$. For $v=1.5$ we report only the conservative $L$ ceiling and a numerical candidate below it. No sharp claim for that diagnostic is needed for the primary design.
