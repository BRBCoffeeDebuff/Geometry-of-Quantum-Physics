# Two calibrated projections of the energy simplex

[Picture](arcaddress.md) · [Literature](arcaddress-protocol.md) · [Checks](arcaddress-check.md)

## The apparatus

Take $d\ge2$ optical paths of one fixed energy $E>0$. At the time of the local delays, the commuting observables $X_j=H_j/E$ are nonnegative on the occupied shell, with $\sum_{j=1}^d X_j\le I$. Write $X_0=I-\sum_j X_j$ for everything else. Ground offsets are subtracted. This requires a known energy budget, for example initially empty storage, complete accounting and no work added during capture. A local energy measurement here means the **joint spectral law at storage**, before retrieval. No discreteness of the individual spectra is assumed.

Purify capture to an isometry $V$ and retrieval to $W$, including records, unused ports and inaccessible degrees of freedom. Use the same two maps every run with no information about the choice of setting except through the following trusted unitary. For row $r$ of an $m\times d$ array $c$ in $[0,1]$ let
$$
 Y_r=\sum_j c_{rj} X_j,\quad U_r=e^{i\phi Y_r},\quad
 D_r |j\rangle=e^{i\phi c_{rj}}|j\rangle,\quad \phi=\pi/2.
$$
Here $\phi$ is dimensionless. With the standard $E=b\omega$ convention the maximum time magnitude is $\phi b/E$. Simultaneously reversing the sign convention conjugates all phases. Require every nonbaseline row to contain a zero and a one **on named paths**. Add $U_0=D_0=I$ for the baseline.

## External comparison

Keep a reference of dimension $d$ and prepare $\Phi=d^{-1/2}\sum_j |j\rangle |j\rangle$. Count a pass only for projection onto $(I\otimes D_r)\Phi$ after applying $WU_rV$ to the second factor and ignoring its environment. Loss is a failure. This is standard normalized Choi verification. One entangled preparation and $m+1$ joint projection settings still require $d$ controllable receivers, the calibrated array and the reference.

A substitute uses two full bases per setting. Test each path and each Fourier input against its target, for $2d(m+1)$ preparation and readout pairs. By the [complementary-basis bound](arcaddress-protocol.md), Choi failure is at most the sum of the two average failures. To see it, remove $D_r$ on output. In the Choi picture each average success tests the subspace spanned by $|\bar v_j\rangle |v_j\rangle$ for one basis. All cross overlaps are $1/d$, so the two projections multiply in either order to $|\Phi\rangle\langle\Phi|$. Sum the complementary projections. This uses trusted quantum inputs and calibrated optical probabilities.

## Exact criterion

**Within this class of arrays, perfect comparisons force whole routing on every path for every permitted device if and only if each column $c_j$ is outside the convex hull of the remaining columns and the spill column $c_0=0$.** Necessity here allows arbitrary spectra and degeneracies within the budget.

A pass with certainty implies
$$
 WU_r V|j\rangle=e^{i\phi c_{rj}}|j\rangle f_r
$$
with a common unit environment vector $f_r$ for that row by purity and comparison of reference coefficients. Put $g_r=\langle f_0|f_r\rangle$ and $z_{rj}=\langle Vj|U_r|Vj\rangle$. Isometry gives $z_{rj}=e^{i\phi c_{rj}}g_r$. All phase averages obey $\Re z+\Im z\ge1$ because $0\le Y_r\le1$. At the two named endpoints this yields $\Re g_r\pm\Im g_r\ge1$. Since $|g_r|\le1$, necessarily $g_r=1$. Equality in the unit disk now forces a single phase almost surely and the arc has no alias. Thus $Y_r=c_{rj}$ almost surely on input $j$.

By joint commutation the same storage sample satisfies all rows. Its vector of effective delays is $\sum_{k=0}^d x_k c_k=c_j$. The condition in the theorem forces $x_j=1$. The spectral subspaces for different $j$ are disjoint, so the joint energy law on $\sum_j a_j |j\rangle$ is $\sum_j |a_j|^2\delta_{e_j}$, with $e_j$ the whole deposit on $j$. This uses the Born rule.

Conversely, if the indicated convex combination exists, store input $j$ in a joint energy eigenstate of precisely those fractions, leaving $x_j=0$. Store the other inputs correctly. Give the states orthogonal equal-energy tags and retrieve each into its corresponding optical path, extending isometrically. Every phase, including that on coherent combinations, is identical. A known sparse spectrum could rule out such a construction separately.

## Settings and precision

Take $c_j=(\cos\beta_j,\sin\beta_j)$ with $\beta_j=(j-1)\pi/[2(d-1)]$. Dotting with $c_j$ strictly exposes its own column. A single scalar row with possible spill can expose at most one positive label besides the origin. Even without the endpoint restriction a lower nonnegative scalar can be copied by diluting the largest with spill. If spill is excluded, two paths can use one row.

For on or off patterns the exact criterion is distinct nonzero columns. A binary coordinate at an endpoint forces every constituent to agree. Thus $\lceil\log_2(d+1)\rceil$ rows suffice and are necessary, using binary integers $1,\ldots,d$. Every row has both values even for odd $d$. This counts configurations, leaving the receiver count and resolution as separate costs.

## Imperfect comparisons

For every test let the Choi failure be at most $e<1$. Projection and normalization of the success component give a unit vector $f_r$ and total joint vector error at most $\sqrt{2(1-\sqrt{1-e})}$. The reference basis gives a bound for each path
$$
 t=\sqrt{2d(1-\sqrt{1-e})},\qquad |z_{rj}-e^{i\phi c_{rj}}g_r|\le 2t .
$$
The second estimate compares two inner products of unit vectors. The endpoint inequalities now imply $1-\Re g_r+|\Im g_r|\le 2\sqrt2 t$, hence $|z_{rj}-e^{i\phi c_{rj}}|\le\epsilon=(2+2\sqrt2)t$.

For $u=\phi(Y_r-c_{rj})$, both $|\mathbb E_j\sin u|$ and $\mathbb E_j(1-\cos u)$ are bounded by $\epsilon$. On this arc $|u-\sin u|\le(\phi-1)(1-\cos u)$. The ratio on $[0,\phi]$ increases since $2(1-\cos u)-u\sin u\ge0$ by $\tan(u/2)\ge u/2$. It follows that
$$
 |\mathbb E_j Y_r-c_{rj}|\le\epsilon .
$$
For the circle, dot with $c_j$ and use the gap to the next vertex $\gamma=1-\cos(\pi/[2(d-1)])$. For binary columns, sum the absolute coordinate mismatches, which have a fixed sign within each row. Thus
$$
 \mathbb E_j(1-X_j)\le M=\min\{1,\sqrt2\,\epsilon/\gamma\}
$$
for the circle, with $M=\min\{1,m\epsilon\}$ for binary labels.

For a general input, equip fractions including spill with half their $\ell^1$ distance. For any real 1-Lipschitz $f$, $\|(f(X)-f(e_j))V|j\rangle\|^2\le\mathbb E_j(1-X_j)^2\le M$. The operator with those columns has norm at most $\sqrt{dM}$ by its Frobenius norm. Compress by $V^\dagger$ and take the input expectation. The discrepancy of every such average is at most $\min(1,\sqrt{dM})$. This loose estimate controls transport of the distribution, allowing arbitrarily close fractions. It gives no finite-error bound on the probability of an **exact** endpoint.

The sharp cap and genuine local control are essential. With unaccounted work an extra four units on a binary-addressed receiver can give a full $2\pi$ alias. A device given the setting over a wire can synthesize the target while storing the same split on every trial. Without joint commutation the classical vector of simultaneous fractions used here needs a separate definition.
