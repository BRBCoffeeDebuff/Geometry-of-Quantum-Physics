# 39H · The geometry of lists of hypothetical responses

[Reader](pairs.md) · [Protocol](pairs-protocol.md) · [Numerics and controls](pairs-check.md)

## 1. Why a list exists under the null

Prepare a positive mixture of coherent states of one mode and vacuum in the other input. Choose an unordered pair uniformly and independently of the preparation, after launch. Randomly orient the ports. For a fixed amplitude $\alpha$, an ideal balanced splitter produces a product of two coherent states of magnitude $|\alpha|/\sqrt2$, possibly with different phase shifts. Randomize both phases independently and erase any other port or partner distinction. Conditional on the input, each selected station $i$ gets the same density operator whenever used,
$$
\rho_u=\sum_{n=0}^\infty e^{-u}\frac{u^n}{n!}|n\rangle\langle n|,\qquad u=|\alpha|^2/2 .
$$
No photon-number calibration is required at the stations. Allow arbitrary local effects $E_i$, independent of the other selection. Assuming local product measurements and fresh receivers, the outcome law conditional on $u$ factors with parameters $a_i(u)=\mathrm{tr}(E_i\rho_u)$. Shared classical randomness independent of the choice can be included by further conditioning. Shared quantum matter or a common veto needs its own analysis.

Sample $m$ independent uniforms conditional on these inputs. Mark $i$ if its uniform is at most $a_i$. Reading any two entries of the resulting binary vector has exactly the desired pair law. This is a mathematical coupling, with no physical copying of the light. The same argument applies to any classical waveform with a common local random response model under this switching. The factorization to extension step is [Kunjwal, Theorem 1](pairs-protocol.md). Matching the observed single probabilities across partners alone does **not** establish this premise.

## 2. Count marks

Let $A,B\in\{0,1\}$ be selected bits and use the dimensionless records $p=\mathbb E[(A+B)/2]$ and $c=\mathbb E[AB]$. Conditional on a list containing $k$ marks, uniform sampling without replacement gives the point
$$
(p_k,c_k)=\left(\frac{k}{m},\frac{k(k-1)}{m(m-1)}\right).
$$
All possible averages form exactly the convex hull of these $m+1$ points. Every mixture is realizable by choosing a list size and a uniformly random subset of that size. For unsymmetrized data this polygon characterizes the two averages only. The full question is feasibility of one nonnegative distribution over the $2^m$ lists matching **all** measured pair probabilities.

For every integer $0\le j<m$, $(k-j)(k-j-1)\ge0$ gives
$$
m(m-1)c\ge2jmp-j(j+1).
$$
These lines join adjacent dots. Together with $c\le p$ they give the whole polygon. The primary statistic is the $j=1$ inequality, equivalent to the [second Bonferroni bound](pairs-protocol.md),
$$
Z=\frac{A+B}{2}-\frac{m-1}{2}AB,\qquad
\mathbb E Z\le\frac1m .
$$
Indeed $(k-\binom{k}{2})/m\le1/m$, with equality for $k=1,2$. For $m=2$ this merely bounds the probability of any click by one. For $m=6$ and $p=0.24549103$, $j=1$ gives $c\ge(6p-1)/15=0.03152974$.

## 3. How much stronger is the coherent-light requirement?

**Closure theorem.** For finitely many fixed stations, unrestricted intensity mixtures and unrestricted individual binary effects, the closure of the coherent-light pair tables equals the full joint-extension polytope. This concerns possible tables when the response functions can be chosen as well as the source. It is not a reconstruction for a given instrument.

One inclusion follows from the list proof and closedness of the finite polytope. Conversely, give each list of positive weight a distinct index $s=1,\ldots,L$. Use that weight for a coherent pulse with mean $2Ds$ and integer $D>0$. Each half now has Poisson mean and variance $Ds$. At station $i$ use the diagonal projector accepting number $n$ exactly when it lies in a bin $D(s-1/2)<n\le D(s+1/2)$ whose list has mark $i$. The bins are disjoint. By Chebyshev, a half misses the intended bin with probability at most $4s/D$. A union bound gives total variation error at most $8L/D$ for **each** pair. Let $D$ grow. This explicitly constructs fixed local effects for each approximation. The power requirement diverges. A fixed energy budget or restrictions on responses could shrink the set.

Closure matters. With fixed effects, a common strictly positive intensity gives positive probability to every number on each arm. Two nonzero effects then give strictly positive coincidence probability. Even a mixture with any mass at positive intensity has the same property. Vacuum alone with fixed independent effects is a product distribution. Thus a table with equal positive marginals and exactly zero coincidences cannot be achieved exactly by this fixed-effects coherent model, even when an abstract extension exists. Additional shared randomness allowing the effects themselves to change together can realize a prearranged list exactly. No finite-precision separation inside the closure follows from an exact-zero argument.

## 4. Single photon and the conventional alternative

The same splitter sends $|1,0\rangle$ to a superposition of $|1,0\rangle$ and $|0,1\rangle$ with equal weights. Independent phase averaging leaves their equal mixture. The two matched quantum receivers have vacuum hit rate zero and one-photon hit rate $r=0.49098206072$ from [39F](poisson-proof.md). Thus $p=r/2$ and $c=0$. The predictions violate the list condition exactly when $mr/2>1$. For the other direction put mass $r/2$ on each possible singleton and the rest on the empty list. The smallest violating $m$ here is five. A perfect binary photon receiver would need just three.

With two **identically responding** stations under the coherent null, conditional independence instead gives $p=\mathbb E a$ and $c=\mathbb E a^2$. Hence $p-2c\le1/8$ from $a-2a^2=1/8-2(a-1/4)^2$. This also holds if $c\ge p^2$ by an independent argument. For unequal monotone detectors the standard covariance inequality is $c\ge p_Ap_B$ and this need not equal $p^2$. The matched test is simpler where matching is reliable. A [counterexample](pairs-check.md) shows the cost of ignoring it.
