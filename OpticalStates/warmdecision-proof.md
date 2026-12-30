# Stopped decisions on displaced thermal signals

[Guide](warmdecision.md) · [Precedents](warmdecision-protocol.md) · [Tests](warmdecision-check.md)

## 1. What the observer can access

A repeated binary transmitter has sign $+$ or $-$. In each round, conditional on the available classical history, choose a finite-energy difference wave $\alpha$ independent of the unknown sign at that same history. Receive a **fresh** common-temperature Gibbs probe displaced by $\pm\alpha/2$. The observer can select modes, retain quantum memory, perform instruments and request more pulses or stop. Controls use the same maps in either hypothesis. No purification, correlated side record, direct source access or sign-dependent timing is available. Require finitely many rounds before a finite announcement. For continuous fields allow arbitrary finite collections of regular modes per round. The [screen](warmdecision-protocol.md) identifies the prior sequential information inequalities.

Price each round in units of $k_{\rm B}\Theta$ by its dimensionless difference energy $E=\sum g_i|\alpha_i|^2$, $g_i=\hbar\omega_i/(k_{\rm B}\Theta)>0$. For a continuum use $E=\int g|\alpha|^2d\mu$ as in [47L](openfield-proof.md). Actual mean excess energy on either symmetric branch costs $E/4$ in these units. There is no claim about total work, the source's recovery process, detector reset or duration.

## 2. An exact lower bound including all requested pulses

For finite Gibbs modes with $\tau=Z^{-1}e^{-H}$ and $H=\sum g_i n_i$, displacement differences obey
$$
 D(\rho_+\|\rho_-)=D(\rho_-\|\rho_+)=E .
$$
Conjugate by the inverse of one displacement. The entropy is unchanged and the expectation of $H$ increases by $E$ because all initial first moments vanish. This is the equal-covariance thermal case of the known Gaussian relative entropy formula. Both states are faithful.

Even in a continuum, finite wave-packet observation cannot exceed $E$. Write $n=(e^g-1)^{-1}$ for the one-particle occupation form and $P$ for the projection onto the tested finite-dimensional mode space. Diagonalize its compression $n_P$. The thermal divergence of the compressed displacement is
$$
 \langle P\alpha,\log(1+n_P^{-1})P\alpha\rangle
 =\int_0^1\langle P\alpha,(n_P+t)^{-1}P\alpha\rangle\,dt \le E.
$$
For each $t>0$ the integrand is the maximum of $2\operatorname{Re}\langle\alpha,u\rangle-\langle u,(n+t)u\rangle$ over tested vectors $u$. Allow the entire form domain instead and integrate to get the bound. Finite packet partitions as in [47L §2](openfield-proof.md) can approach it.

Let $Y$ include every answer, missed decision or timeout by a given round. By relative entropy monotonicity,
$$
 D(P_+^Y\|P_-^Y)\ \le\ \mathbb E_+\sum_{\rm used} E_i ,
$$
and the reverse bound uses the other sign. Indeed for a classical register with quantum memory the divergence is the divergence of its classical law plus the conditional memory divergences averaged in the first law. Tensoring with a fresh input on an active history adds at most its $E_i$ there. The next instrument or feedback operation cannot increase the total. Keep inactive histories frozen. Induct from identical initial memories. This proof is exact for finite horizons and extends by truncating at round $m$, recording the unresolved status and taking $m\to\infty$ by lower semicontinuity and monotone convergence of the expected costs. The register argument also works by integration for regular classical outcomes.

If the receiver stops almost surely under both signs and the two conditional error probabilities are at most $\epsilon<1/2$, data processing to the binary answer and monotonicity in the two errors give
$$
 \boxed{\displaystyle \mathbb E_{\pm}\sum E_i\ge
 L_\epsilon=(1-2\epsilon)\log[(1-\epsilon)/\epsilon].} \tag{1}
$$
For an unresolved symbol use the divergence of all three output probabilities rather than renormalizing on answers. Even with unbounded expected energy, an unambiguous finite declaration of positive probability is impossible under the assumptions. At any finite step the record-memory states under the two signs have the same support. Tensoring faithful inputs preserves this property, as does applying the same instrument, since each zero-probability effect on one support vanishes on the other. Equivalently every finite decision event with positive probability has a positive-probability subset reached before a fixed cumulative cost cap. Freeze before exceeding this cap and apply the finite-horizon divergence bound in both directions. A countable union over rounds proves the claim. A continuous ideal measurement with locally bounded evidence has the related obstruction in [26O](../Fields/watch.md).

## 3. Where the time geometry appears

For matched quadrature observations define $R=\sum|\alpha_i|^2\tanh(g_i/2)$. The sufficient statistic on one round is standard normal shifted by $\pm\sqrt R$. Its two classical divergences are $2R$. The same stopped bound now applies to the expected sum of $2R_i$. In [47D's normalization](warmstrip-proof.md), $R$ equals the free-edge minimum of the strip for the accumulated difference wave divided by the action unit. Since $2\tanh(g/2)<g$, these observations fall short of the full information price at positive gap. A classical Gaussian waveform with the same signed means and covariance gives the same stopped quadrature laws.

For one gap $g$, put $z=\tanh(g/2)$. A fixed quadrature pulse of difference energy $g[\Phi^{-1}(\epsilon)]^2/z$ attains the target. In the ideal continuous weak limit the cumulative log likelihood has drift $\pm1$ and variance rate 2 in clock $s=2\sum R_i$. Stop at $\pm A$, $A=\log[(1-\epsilon)/\epsilon]$. The likelihood ratio at exit gives error $\epsilon$ by reflection and change of measure. The stopped process minus its drift is a martingale. Truncate the stop, bound the stopped log likelihood by $A$ to bound mean exit time, then pass to the limit. Mean $s$ equals $(1-2\epsilon)A$. Price is $gL_\epsilon/(2z)$. Arbitrarily fine monitoring is a limit. A discrete reader can overshoot. As $g\downarrow0$ the ratio tends to one if duration and bandwidth are free. At exactly zero temperature the reference Gibbs states become pure and the finite-temperature argument fails.

## 4. A simple high-confidence construction at any one fixed gap

This uses a known optical idea, cancel a candidate field and count. Let $A=\log(1/\epsilon)$ and $m=\lceil(A+\log2)/g\rceil$. Use a pilot homodyne pulse of squared difference $b_p=\sqrt m$. Its sign error $p=\Phi(-\sqrt{z b_p})$ tends to zero. Request a fresh pulse with $b_v=m+m^{3/4}$. Translate the verification mode to cancel the opposite of the pilot guess. Accept the guess at $m$ or more counts. Otherwise discard the round's guess and restart independently on the **same** unknown sign.

When wrong, the verification mode is thermal and accepts with probability $u=e^{-gm}\le\epsilon/2$. When correct it is displaced by squared amplitude $b_v$. The count has mean $b_v+\bar n$ and variance $(2\bar n+1)b_v+\bar n(\bar n+1)$, $\bar n=(e^g-1)^{-1}$. Hence by Chebyshev the correct acceptance probability $a$ tends to one. Each round stops with probability $s=(1-p)a+pu$. Then
$$
 \Pr(\text{wrong})=pu/s,\quad \Pr(\text{no answer by }j)=(1-s)^j,\quad
 \mathbb E\sum E_i=g(b_p+b_v)/s .
$$
Eventually $s>1/2$, giving error at most $\epsilon$ and price $A(1+o(1))$. This matches the leading term of (1), with no claim of optimality for finite error. The construction allows unbounded pulse strength as precision increases. A coherent concentration of repeated identical probes at one frequency can also pool the total displacement into one thermal mode. Both descriptions assume ideal optical control and a supplied number measurement.

If a guess is stored, its subsequent stability is a separate question. A monitor of a coherent source also needs the actual quantum instrument to predict the joint postmeasurement state. These inequalities concern inference about known alternatives and do not establish collapse.
