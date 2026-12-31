# 61K · A fastest response would spread across infinitely many modes

[Index](README.md) · [Prior work and test design](purity-protocol.md) · [Program](purity.py) · [Data](purity-data.csv) · [Matrices](purity-tests.csv) · [Controls](purity-controls.csv) · [Replay](README.md#replay)

Suppose we give the receiver a fixed budget of sensitivity. Test it with orthogonal pulse shapes of equal energy and add their readings. Now ask it to respond as quickly as possible while guaranteeing that a delayed dimmer copy can never win, for **every** pulse and **every** lag in an interval.

It cannot reach the [shortest mean response time](memory.md) of the ideal power model. It can come arbitrarily close. The price is that **even the best matched pulse gets a vanishing fraction of the budget**. Increasingly many modes must share the sensitivity. Here we prove this for every sequence approaching that time, and give an explicit family for which the price can be calculated.

![Effective number of temporal modes of a family of translated windows as their excess mean lag shrinks, and finite matrix estimates](purity.png)

For example, if the maximum delay is one time unit and the filtered transmission is 25%, the ideal mean is $2/3$. In our window family an excess lag of $1/12$ costs about 11 effective modes. At $1/192$ the cost is about 161. These finite numbers illustrate one construction. The proof for all receivers is a limit theorem.

## Precise claim

Use the [history convention of 61J](coherent.md). Express time in units of maximum delay $D>0$. Let $S_\tau$ be right translation on $L^2(0,\infty)$ with zeros inserted at the front. Take a positive trace-class response $Q$ with $\operatorname{Tr}Q=1$ and fixed $0<w<1$. Require

$$
Q\ \succeq\ w S_\tau Q S_\tau^\dagger,\qquad 0\le\tau\le1 .
$$

This says that a dimmer delayed input cannot give a larger quadratic reading at the observation time. Call the eigenvalues and orthonormal eigenmodes $p_i,v_i$. Define the age density and mean by
$$
q(t)=\sum_i p_i |v_i(t)|^2,\quad
m(Q)=\int_0^\infty t q(t)\,dt .
$$
Thus the mass in an age interval is the sum of responses to an orthonormal basis of inputs supported there. One isolated impulse need not measure this density. The normalized purity $P=\operatorname{Tr}Q^2$ and effective mode count $1/P$ follow [van Enk](purity-protocol.md). Cauchy–Schwarz gives $\|Q\|_{\rm op}=\max_i p_i\le\sqrt P$. The operator norm is the best response to a unit vector. The dimensional mean lag is $Dm(Q)$.

**Result.** The infimum of $m(Q)$ is $m_*=\sqrt w/(1-w)$. Whenever $m(Q_j)\to m_*$, $\operatorname{Tr}Q_j^2\to0$. In particular the infimum is unattainable at finite nonzero total sensitivity. The bound does not apply to an unrestricted multiplication operator on a continuous time axis, a finite list of tested pulses, or a single response to light averaged over settings.

## Proof

### 1. The sensitivity densities must converge

Positivity implies the scalar comparison $q(t+\tau)\ge w q(t)$ almost everywhere for each allowed delay. Indeed, take the trace against multiplication by the indicator of any age interval. The [61H proof](memory.md#the-fastest-protected-response) applies. We need its near-equality behavior.

Drop the sequence index temporarily. Put $a=\sqrt w/(1+\sqrt w)$, $h(r)=\sum_{n\ge0} q(n+r)$ on $[0,1)$ and $M=\operatorname{ess\,sup}_{r<a}h(r)$. The excess mean is the sum of two nonnegative differences
$$
\left(\int\lfloor t\rfloor q(t)\,dt-\frac{w}{1-w}\right)
+\left(\int_0^1 r h(r)\,dr-a\right).
$$
The second difference equals
$$
\int_0^a (a-r)(M-h(r))\,dr+
\int_a^1(r-a)(h(r)-wM)\,dr .
$$
This uses $a^2=w(1-a)^2$ and $h(s)\ge wh(r)$ for almost every pair $s>r$. Both integrands are nonnegative. Since $h$ integrates to one, $h(r)\le1/[w(1-r)]$ almost everywhere. On a fixed neighborhood of $a$ both $h$ and $M$ are uniformly bounded. Outside an arbitrarily small neighborhood the two displayed weights stay bounded below. Therefore as the gap goes to zero, $h$ differs in $L^1$ by a vanishing amount from the two-level function $M$ then $wM$. Normalization forces $M\to1/[a+w(1-a)]$.

To unfold this conclusion define $g=(q-wS_1q)/(1-w)$, a probability density. The first difference above is exactly $\int\lfloor t\rfloor g(t)\,dt$, by shifting the integral. Thus the mass of $g$ beyond the first unit interval vanishes. Its fold equals $h$, so $g$ converges in $L^1$ to the limiting two-level density on that first interval, zero elsewhere. Finally $q=(1-w)\sum_{n\ge0}w^n S_n g$ in $L^1$. Consequently $q_j\to q_*$ in $L^1$, with
$$
q_*(n+r)=Cw^n
\begin{cases}1 & 0\le r<a,\\ w & a\le r<1,\end{cases}
\qquad C=\frac{1-w}{a+w(1-a)} .
$$

### 2. The cross terms must disappear

Use the integral kernel $K_j(t,u)$ formed from the spectral expansion. For a positive trace-class operator with density $q$ this expansion gives $|K(t,u)|^2\le q(t)q(u)$ almost everywhere. We never evaluate an arbitrary square-integrable kernel on the diagonal. See [the diagonal-density reference](purity-protocol.md).

From any subsequence take a further subsequence along which $q_j\to q_*$ almost everywhere. Use only a countable dense set of shifts, the rationals in $(0,1]$, in what follows. All required almost-everywhere statements also hold after countably many rational translations, outside a common null set. Extend the kernels and densities by zero at negative arguments.

For each such $\tau$ apply the same kernel estimate to $Q_j-wS_\tau Q_j S_\tau^\dagger$, whose density is $d_j(t)=q_j(t)-wq_j(t-\tau)$. It gives
$$
|K_j(t,u)-wK_j(t-\tau,u-\tau)|^2\le d_j(t)d_j(u).
$$
Whenever $q_*(t)=w q_*(t-\tau)$, the right hand side tends to zero. The other factor stays bounded almost everywhere along the chosen subsequence. We use this equality to move a pair of distinct times until one of them lies before the receiver's history.

* Take $0<u<t<1$ with $a<t$. Choose a rational $\tau$ strictly between $\max(u,t-a)$ and $t$. The older age crosses the step in the density, while $u-\tau<0$. Thus $K_j(t,u)\to0$.
* For $0<u<t<a$, shift both ages forward by a rational $\tau$ with $a<t+\tau<1$. The first case gives convergence to zero there. The same estimate at $t+\tau$ then gives $wK_j(t,u)\to0$.
* For $t>1$ shift back repeatedly by one, using exact saturation in the limiting density. Either the younger age becomes negative or we reach the first interval. The other half of the plane follows by Hermitian symmetry. Boundaries and the diagonal have two-dimensional measure zero.

We have almost-everywhere convergence of the kernels to zero along the selected subsequence. The majorants $q_j(t)q_j(u)$ converge in $L^1$ to $q_*(t)q_*(u)$, by the product difference bound $2\|q_j-q_*\|_1$. Integrating, for example by Fatou's lemma on the nonnegative difference of majorant and squared kernel, gives $\operatorname{Tr}Q_j^2=\iint|K_j|^2\to0$. Every subsequence has such a further subsequence, proving the full result. No trace-one operator has zero purity.

### 3. The limiting mean really is approachable

Take the unit window $v_e=e^{-1/2}\mathbf1_{[0,e]}$ for width $e>0$, where the prefactor means $1/\sqrt e$. Average its translates with density $q_*$,
$$
Q_e=\int_0^\infty q_*(s)|S_s v_e\rangle\langle S_s v_e|\,ds .
$$
The integral converges in trace norm. It is ordered since the mixing density obeys every shift inequality. The mean is $m_*+e/2$. This construction needs arbitrarily fine temporal structure as $e$ shrinks. It does not keep bandwidth fixed.

For $0<e\le a$ the purity is
$$
P_e=\frac{2e}{3}\int q_*^2-\frac{C^2 e^2}{6(1+w)} .
$$
Indeed translated windows have overlap $(1-|s-t|/e)_+$. For $0\le u\le e$ the autocorrelation $\int q_*(s)q_*(s+u)\,ds$ starts at $C^2[a+w^2(1-a)]/(1-w^2)$ and decreases by $C^2 u/(1+w)$. At each drop a segment of length $u$ loses a factor $1-w$ times the squared height there. Summing the geometric series gives this slope. Integrate twice the autocorrelation against $(1-u/e)^2$ on $[0,e]$ to get the formula.

## What breaks the conclusion?

With only the full unit delay required, take one unit vector $v$ supported in $[0,e]$ with $e<1$, and mix its integer translates with probabilities $(1-w)w^n$. The shift inequality holds at one. The translates are orthogonal, and purity is $(1-w)/(1+w)$ even as $e\to0$. Mean lag approaches the smaller single-delay limit $w/(1-w)$. Intermediate shifts can violate the order. This is an essential difference between testing one lag and a continuous range.

## Independent checks and experimental meaning

The [continuum calculation](purity-data.csv) compares quadrature across the jumps with the closed formula to $10^{-11}$. A separate infinite discrete train uses autocorrelations at 96 through 1,536 bins per delay and five window widths. Final absolute errors are below $10^{-4}$. [Finite matrices](purity-tests.csv) build each shifted window directly, with truncated last windows. Eigenvalues check the shift order for every integer lag to $10^{-9}$. These compressed models have a different boundary. Their mode counts are not continuum proofs. The [one-delay control](purity-controls.csv) preserves full-shift order and fails a one-sixth shift.

A coherent probe in a specified shape can measure a quadratic response. Phase scans between basis probes recover cross terms as in [61J](coherent.md). In a conventional one-photon description with effect $Q$, the expectation is exactly the same quadratic form. A limited set of probes does not certify the trace over all modes or the whole delay interval. Extra calibration is essential. This limit theorem alone does **not** give an experimental rejection threshold at a finite gap in mean time. A quantitative bound is the next objective.

**Simplicity check.** The scalar power model reaches the ideal time by treating every instant separately. A response with finite total sensitivity cannot do that. The proof makes the hidden cost of this idealization explicit, while the conventional mode decomposition remains the shorter calculation for a given instrument. No discrete action, firing event or physical clock law follows from the normalization.
