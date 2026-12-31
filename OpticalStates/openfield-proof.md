# The leading fringe cost on a thermal Weyl field

[Explanation](openfield.md) · [Sources](openfield-protocol.md) · [Numerics and finite test](openfield-check.md)

## 1. Statement and domain

Use dimensionless frequency $g=\hbar\omega/(k_{\rm B}\Theta)>0$ at fixed $\Theta>0$. The one-particle space has spectral representation with measure $d\mu$, allowing polarization, continuous spectrum and atoms. Put $X(g)=\coth(g/2)$. Specify the local thermal state on Weyl displacements by
$$
 \langle W(f)\rangle_\Theta=\exp[-\langle f,Xf\rangle/2],\qquad
 f\in\mathcal D=\{f:\langle f,X f\rangle<\infty\}.
$$
This is the [thermal characteristic function](openfield-protocol.md) in the convention $W(f)=\exp(a^\dagger(f)-a(f))$. The domain uses a quadratic form. No trace on a global Fock thermal density matrix is needed.

Fix a nonzero displacement difference $\alpha\in\mathcal D$ with spectral mass $db=|\alpha|^2d\mu$, $B=\int db$ and
$$
 0<E=\int g\,db=\frac{E_\Delta}{k_{\rm B}\Theta}<\infty .
$$
Consider $N$ receivers. Each entire local field has the above marginal. Restrict depth to at most a **fixed** $k$ across receivers. It suffices to impose [47H's mixture condition](depth-proof.md) on every finite collection of local modes in the form domain. The upper bound works under this operational definition even if decompositions vary between finite restrictions. The lower construction is a mixture of group products on the field algebra itself. Finite restrictions are regular since the local states are regular, by Cauchy–Schwarz applied to increments on each receiver.

Let $V_*$ be the supremum of $|\langle W(\alpha)^{\otimes N}\rangle|$ over these states and $G=N/k$. Then
$$
 \boxed{\displaystyle \lim_{N\to\infty}\frac{-\log V_*}{\sqrt G}
       =\pi\sqrt{E/2}.} \tag{1}
$$
This is a sequence of optimizations, permitting a different preparation for each array size. In contrast the independent product has $-\log V=N\int X\,db/2$ by the input law. An ordinary classical Gaussian phase has the same characteristic function at this variance. The optimization also uses the noncommuting quadratures and full local thermal state.

## 2. The restriction from finitely many tested packets

On a compact range $0<a\le g\le b<\infty$ select a finite partition into bins $I$. For every nonempty bin use the mode $e_I=\mathbf1_I\alpha/\sqrt{b_I}$ with $b_I=\int_I db$. The restricted thermal marginal is a product Gibbs state with relative variances $x_I=b_I^{-1}\int_I X\,db$ and gaps $g_I=\log[(x_I+1)/(x_I-1)]$ between the endpoints of $I$. The remaining displacement outside the selected range is one extra orthogonal mode if nonzero.

The [47K upper bound on overlap](twotones-proof.md) only used a thermal constraint on the selected set. A translation on the extra mode is a unitary spectator in its interval estimate. Thus the liminf in (1) is at least $\pi\sqrt{\sum_I b_I g_I/2}$. Refine this **fixed** test after taking the liminf, then exhaust the frequency axis. The sums approach $E$ by squeezing between endpoint sums and integrability. This also gives divergence of the normalized log cost if $E=\infty$ but $\alpha\in\mathcal D$.

## 3. Restoring the full thermal field without additional dephasing

For the construction choose finitely many such packets, this time including the bottom interval $(0,g_0]$ if active. Use upper endpoints $h_I$ as their gaps. Outside their span take vacuum. Before restoring noise, require the **whole active packet set** at each receiver to have the product thermal marginal at these gaps. The marginal covariance factor on the field is then
$$
 X_0=1+\sum_I [X(h_I)-1]|e_I\rangle\langle e_I|\ \le X
$$
as forms. This follows bin by bin from monotonicity of $X$ and the projection bound. Set $R=X-X_0\ge0$.

Take the real bilinear form of $R$ on $\mathcal D$ and write $d=R(\alpha,\alpha)$. If $d>0$ let $\ell(f)=R(f,\alpha)/\sqrt d$, else take $\ell=0$. Then $R_0=R-\ell\otimes\ell\ge0$ and $R_0(\alpha,\alpha)=0$. Multiplying each local characteristic function by $\exp[-R_0(f,f)/2]$ is a local classical Gaussian noise operation. Its validity follows on any finite Weyl test by averaging phases linear in the test arguments, equivalently positivity of the ordinary Gaussian kernel times the Weyl positivity matrix. This defines a consistent operation on the algebra for unbounded forms on their stated domain.

In addition, apply phases $\exp(i Z_j\ell(f))$ using centered normal random variables with marginal variance one and $\sum_j Z_j=0$ surely. For $N\ge2$, scale independent centered standard normal draws after subtracting their sample mean by $\sqrt{N/(N-1)}$. Each phase defines a Weyl automorphism. This mixture of local operations preserves depth. After both operations the local state has **exactly** the thermal characteristic function for every $f$, while the joint expectation at $(\alpha,\ldots,\alpha)$ is unchanged. This explicit restoration prevents an error proportional to $N$ from even a small unresolved thermal variance. It relies on allowing common classical randomness.

For compact spectral support one can already finish. Use the construction in [47K](twotones-proof.md) on the packet set. After restoring noise the limsup is bounded by $\pi\sqrt{\sum_I b_I h_I/2}$. Refine the finite partition to get the opposite inequality to §2. For unbounded support one fixed partition leaves vacuum loss $N\int_{\rm tail}db/2$ which cannot be dropped before taking the limit.

## 4. Allowing arbitrarily high frequencies

We give the details because a simple exchange of limits here would be unsafe. Fix $0<\delta<1/4$, a bottom endpoint $g_0>0$ and ratio $1+\epsilon>1$. Above the bottom interval use geometric bins of this ratio. Extend the upper endpoint step function $h(g)$ to all positive frequencies. Then
$$
 E\le E_h=\int h\,db\le (1+\epsilon)E+g_0 B .
$$
The infinite product $c_h=\prod_{I}(1-e^{-h_I})$ is strictly positive because the endpoints grow geometrically. Only finite subsets will be prepared.

Let $a_h=\pi^2 E_h/8$, $L\sim\sqrt{a_h G}$. Use bins up to the largest endpoint at most $\delta L/4$. Denote their active mass by $B_L\to B$. The omitted squared displacement $b_{\rm tail}$ is $o(1/L)$ because the last endpoint is comparable to $L$ and the omitted first energy moment tends to zero. At fixed $k$ the vacuum penalty $Nb_{\rm tail}/2=o(\sqrt G)$.

As in 47K split receivers into $\lceil G\rceil$ blocks of size $s\le k$. Within a block use one sum mode with masses $b_I/(sB_L)$ per packet per receiver and put in its real even minimum-momentum packet through the largest even integer
$$
 T\le (1-2\delta)s B_L L/E_h .
$$
Call the resulting vector $\psi$, vacuum in all orthogonal directions. Let $K$ be the self-adjoint generator of the active displacement on the block, so that $e^{-iK}$ translates the sum mode by $\sqrt{2sB_L}$. By [47J §3](boxfringe-proof.md),
$$
 \tfrac12\|K\psi\|^2\le \frac{a_h}{(1-2\delta)L}(1+o(1)).
$$

### Why a gradual cutoff suffices

Write $H_j=\sum_I h_I\hat n_{jI}$ for active energy at receiver $j$. In a fixed total number sector $t\le T$, the energy at one site is the sum of $t$ independent marks with values $h_I$ of probabilities $b_I/(sB_L)$ and zero otherwise. Its mean is at most $(1-2\delta)L$. Uniformly for $t\le T$, the probability of exceeding $(1-3\delta/2)L$ tends to zero. To see this, truncate individual marks at a fixed large level $M$. The bounded sum has variance $O_M(L)$ and exceeds its expectation by $\delta L/4$ with probability tending to zero. The expected omitted sum divided by $L$ is bounded by a constant times $\int_{h>M} h\,db$, which vanishes as $M$ increases. Use Markov for that part. The sector bounds pass to the packet because energies commute with total number. No finite second energy moment is required.

Choose a Lipschitz taper $\chi$ equal to one through $1-\delta$, zero from one onward and between zero and one. Let $F=\prod_{j=1}^s\chi(H_j/L)$. Then $\|F\psi\|\to1$. We need the stronger fact
$$
 \|[K,F]\psi\|=o(L^{-1/2}). \tag{2}
$$
For the annihilation part at site $j$, each term of the commutator has the coefficient $\sqrt{b_I}$ of the generator, a ladder factor $\sqrt{n_I}$, and a change of taper bounded by $C_\delta h_I/L$. Other sites contribute commuting contractions. The change vanishes unless the input energy there exceeds $(1-3\delta/2)L$ and is at most $(1+\delta/4)L$, since one step has size at most $\delta L/4$. Write $P_j$ for this shell projection. Cauchy–Schwarz over $I$ with weights $h_I$ bounds the squared norm by
$$
 \frac{C_\delta^2}{L^2}\left(\sum_I b_I h_I\right)
 \langle P_j\psi,H_j P_j\psi\rangle=o(1/L).
$$
Indeed sum the squares of the input amplitudes with weights $h_I n_I$ after shifting the output index back. For creation use $n_I+1$ instead, replacing $H_j$ by $H_j+\sum_I h_I$. The geometric sum of active upper endpoints is $O_\epsilon(L)$. The shell mass tends to zero and the number of sites in a block is bounded. This proves (2). A sharp projection followed only by a norm comparison would require a much stronger tail rate.

Consequently $\|K F\psi\|\le\|K\psi\|+o(L^{-1/2})$. The normalized tapered packet has real overlap by parity and at least $1-(1+o(1))a_h/[(1-2\delta)L]$ by $\cos K\ge1-K^2/2$. Every local active energy is at most $L$.

## 5. Completion and limits

The product of these group packets can receive probability $w=c_h e^{-L}$ in a preparation whose whole local active state is exactly the packet Gibbs product. Indeed the latter dominates $w$ times the packet marginal by its smallest allowed eigenvalue. Complete with the product of normalized positive remainders, as in 47K. The remainders have positive real translation expectation for large $L$ because the active thermal characteristic is bounded below by $\exp[-\int X\,db/2]>0$ and $w\to0$. Take vacuum for all inactive modes, then apply §3. We obtain
$$
 -\log V_*\le L-\log c_h+\frac{\lceil G\rceil a_h}{(1-2\delta)L}(1+o(1))+N b_{\rm tail}/2.
$$
Take the limsup divided by $\sqrt G$ first, then let $\delta,\epsilon,g_0$ tend to zero. This yields (1).

For the real pulse notation of [47D](warmstrip-proof.md), finite difference energy plus zero area on a bounded time interval gives $\hat g_{\rm pulse}(\omega)=O(\omega)$ at the origin. This makes the weighted thermal variance finite even with the additional $1/\omega$ in the displacement spectral mass. A nonzero area or a singular zero mode requires a separate representation or infrared regulator. The theorem makes no finite-resource claim about synthesizing thermal fields or coordinating inaccessible radiation.
