# 40F · An exact reserve for output number distributions

[Reader](reserve.md) · [Nearest work](reserve-protocol.md) · [Calculations](reserve-check.md)

## 1. The stock needed for any menu of number transitions

A signal oscillator has occupation $N$ and the whole controller has nonnegative integer stock $B$, both measured in units of action $\hbar$. The controller can have arbitrary degeneracies, including a free memory with zero stock. Its initial state is fixed, independent of the incident number $n$. The joint unitary commutes with the spectral projections of $N+B$. Include all pumps, discarded modes, other work sources and records carrying this charge in the controller. Use it once. An independent ideal monitor measures the outgoing signal number $m$. For an equal-frequency energy balance multiply occupations by $\hbar\omega$ after subtracting ground energies. Conservation of energy alone in a broadband apparatus does not generally conserve this count.

Fix a finite menu $\mathcal M$ of input numbers and target distributions $P_n(m)$. Write $T_n(k)=P_n(m\ge n+k)$ for integers $k\ge1$. Permit total variation distance at most $\epsilon\in[0,1]$ on each row. Define
$$
S(k)=\left(\max_{n\in\mathcal M}T_n(k)-\epsilon\right)_+ .
$$
Then
$$
\boxed{\Pr(B\ge k)\ge S(k),\qquad
\min\mathbb E B=\sum_{k\ge1}S(k),\qquad
B_{\rm cap}^{\min}=\sup(\{k:S(k)>0\}\cup\{0\}).}
$$
All these minima are simultaneous if free memory and arbitrary conserving unitaries are allowed. Infinite mean or unbounded support is understood in the extended sense.

**Necessity.** At the output, $1_{\{N\ge n+k\}}\le 1_{\{N+B\ge n+k\}}$. The expectation of the second projection is the initial probability of $B\ge k$. This argument holds for coherence between different stock sectors. Total variation subtracts at most $\epsilon$ from each required tail. The mean of an integer stock is the sum of its positive tails.

**Sufficiency.** $S$ decreases to zero since the menu is finite, so it defines a probability law with atom $1-S(1)$ at zero. In each target row move up to $\epsilon$ of the largest **positive** gains to zero gain. Equivalently use tails $(T_n(k)-\epsilon)_+$ on positive gains, leave negative gains unchanged and put the difference at $m=n$. This trims at most $\epsilon$ mass even for infinite tails. The modified gain is stochastically dominated by the common stock at every integer threshold, including nonpositive thresholds because stock is nonnegative. Draw them by the same uniform quantile as in [ordered coupling](reserve-protocol.md). Thus $m\le n+B$ almost surely.

To realize all rows with one device, use the diagonal initial stock law just constructed. Write $p(m|n,b)$ for the conditional law given the common quantile lies in the stock atom $b$. Map each occupied input vector as
$$
|n,b,{\rm ready}\rangle\longmapsto
\sum_{m=0}^{n+b}\sqrt{p(m|n,b)}
\,|m,n+b-m,{\rm tag}(n,b,m)\rangle .
$$
Use orthogonal zero-cost tags. Each total sector contains only finitely many specified input columns and they map to orthonormal vectors, so complete them to a unitary in that sector. The direct sum conserves total stock and works without an external announcement of $n$. Tracing out tags can destroy all coherence between incident numbers. This is a construction for histograms and a lower bound on more demanding tasks. No claim about local implementability, finite information processing, or free reset follows.

## 2. A displaced number state

Use $D(\alpha)=\exp(\alpha a^\dagger-\bar\alpha a)$, $r=|\alpha|$. The target is $P_n(m)=|\langle m|D(\alpha)|n\rangle|^2$. The phase drops out on number inputs, even if randomized. Let $\Delta_n=m-n$. With $j=\min(n,m)$, $l=\max(n,m)$, normal ordering and expansion give
$$
P_n(m)=e^{-r^2}r^{2(l-j)}\frac{j!}{l!}
       [L_j^{(l-j)}(r^2)]^2 .
$$
At $r=0$ use the identity. On vacuum the distribution is Poisson of mean $r^2$, so exact finite hard capacity is impossible for any $r>0$ on a menu including zero. For real $s$,
$$
\mathbb E e^{s\Delta_n}
=e^{r^2(e^s-1)}L_n(-4r^2\sinh^2(s/2)).
$$
For example, at imaginary $s=i\theta$ move the rotation through the displacement, combine the two displacements with their Weyl phase and use the diagonal Laguerre entry. The number tails at fixed $n$ decay as a polynomial times a Poisson law, so analytic continuation is valid. This is the [forced oscillator result](reserve-protocol.md) with matching initial and final free Hamiltonians. It yields
$$
\mathbb E\Delta_n=r^2,\qquad {\rm Var}(\Delta_n)=r^2(2n+1).
$$
Even on just one excited input, the mean positive change can exceed the signed mean due to losses. On multiple inputs the maximum of tails need not come from one row.

For $r>0$ the known arcsine law gives $\Delta_n/\sqrt n\Rightarrow 2r\cos\Theta$ with $\Theta$ uniform on the circle. Here is a short check of the [Jacobi-matrix argument](reserve-protocol.md). In the input basis,
$$
D^\dagger N D=N+r(a^\dagger+a)+r^2
$$
after a phase rotation. Subtract $n$ and divide by $\sqrt n$. Within any fixed number of steps of level $n$ the diagonal tends to zero and both neighboring matrix elements tend to $r$. A fixed $h$th moment uses paths of length $h$ returning to $n$. The limiting odd moments vanish and the even moments at $h=2j$ are $\binom{2j}j r^{2j}$. They are the moments of $2r\cos\Theta$, with compact support ensuring moment determinacy. A classical wave of length $\sqrt n$ given the same push has continuous change $r^2+2r\sqrt n\cos\Theta$. This classical comparison already gives the limiting shape but misses discrete probabilities and the vacuum variance.

## 3. The largest required tail over the menu

Let $\mathcal M=\{0,\ldots,M\}$ with $M\to\infty$. For any fixed $x>0$, $k=\lceil x\sqrt M\rceil$,
$$
\max_{n\le M}T_n(k)\to H(x)=\Pr(2r\cos\Theta\ge x).
$$
The row $n=M$ supplies the lower limit. Along a subsequence of maximizing indices take $n/M\to a\in[0,1]$. If $a=0$, the second moment bound forces the tail to zero. Otherwise the limit is $H(x/\sqrt a)\le H(x)$ by the continuous arcsine law. This proves the limit without assuming the last row is largest at finite $M$.

The tails at this scale are bounded by $\min(1,(r^4+3r^2)/x^2)$ for $M\ge1$. Integrate the step functions using dominated convergence to get
$$
\boxed{\lim_{M\to\infty}\frac{\min\mathbb E B}{\sqrt M}
=\int_0^\infty (H(x)-\epsilon)_+dx
=\frac{2r}{\pi}\left[1-\sin(\pi\min(\epsilon,1/2))\right].}
$$
Indeed $H(x)=\arccos(x/(2r))/\pi$ for $0<x<2r$ and zero above. For $0<\epsilon<1/2$ the minimum hard capacity divided by $\sqrt M$ tends to $2r\cos(\pi\epsilon)$ by strict decrease at the crossing. At zero error the hard capacity is infinite for each menu containing the blank. For $r=0$ no stock is needed at any tolerance.

A normalized fixed controller cannot work on all numbers with error $\epsilon<1/2$, even if it has infinite mean. Fix a small $x>0$ with $H(x)>\epsilon$. Its required tail at $k=\lceil x\sqrt n\rceil$ stays bounded below by a strictly positive number, whereas the tail of every probability law tends to zero.

## 4. Which part applies to the two-probe experiment?

Before observing the probe result the controlled push is a mixture of displacements [by 40B](drive-proof.md). Choose one field mode, excite only that mode and measure its number after the interaction. The displacement on it has radius $R$ distributed by the initial control momenta. All other modes may be counted as part of the controller with zero initial occupation. Under **additional conservation of total occupation** the stock lower bound in §1 applies to this marginal histogram. For any nonzero driven mode the scaled tail at fixed $x>0$ tends to $\Pr(2R\cos\Theta\ge x)$ by conditioning on $R$. Here the auxiliary uniform angle is independent. As $x\downarrow0$ this tends to $\Pr(R>0)/2$. Thus exact realization of that unsorted channel on all number inputs fails for every fixed normalized controller. This statement alone places no infinite requirement on the two preparations tested in 40E.

For a deterministic nonzero push a stronger obstruction already appears if the **pure coherent operation** is requested just on the span of zero and one. Purify the starting controller and leave the purifying reference neutral. Exact action on the two basis vectors and their equal superposition requires a common final controller state, since purity gives product outputs and the off-diagonal coherence fixes their controller overlap to one. Conservation of $e^{it(N+B)}$ gives a vanishing cross matrix element at input and at output
$$
\langle0|D^\dagger e^{itN}D|1\rangle\ \langle\chi|e^{itB}|\chi\rangle=0
$$
for the common state $\chi$. The second factor tends to one as $t\to0$. The first has derivative $i\bar\alpha\ne0$ at zero. This contradiction needs no moment assumption on the controller. It is a small-domain version of the [unitary conservation obstruction](reserve-protocol.md). The common-state step would be unjustified for the output histograms alone, or for an arbitrary noisy meter. The addition law for action and its unit were assumptions throughout.
