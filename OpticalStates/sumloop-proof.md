# Which timing information survives in the discarded light?

[Guide](sumloop.md) · [Literature and comparison](sumloop-protocol.md) · [Checks](sumloop-check.md)

## A passive memory with compensated kicks

Take $M$ real displacements in the same rotating quadrature. Between kicks $j$ and $j+1$ insert a beam splitter of power survival $\eta_j>0$ with independent vacuum. Define $t_1=1,\ t_{j+1}=t_j\eta_j,\ t=t_M,\ L=1-t$. The controlled kick at time $j$ has coherent amplitude $q_j\sqrt{t_j/t}$ so that the final amplitude change is $z=\sum_jq_j$. This requires calibrated and potentially large drives. Allow an arbitrary independent initial memory state with a protected partner. After all gaps, measure the memory and partner jointly. Allow history-diagonal phase feedback on the unchanged source and include every result. No intermediate operations.

For $L>0$ and histories $q,q'$ of the same total define

$$
p_j=\frac{t_j-t_{j+1}}L,\qquad H_j=\sum_{i\le j}(q_i-q'_i),\qquad
R=\frac Lt\min_c\sum_{j<M}p_j(H_j-c)^2.
$$

Then the supremum of their source visibility is $e^{-R/2}$. One sequence of preparations and readouts approaches it simultaneously on all fixed pairs. On a bounded total with nonnegative entries the convergence is uniform. The same sequence approaches the infimal binary error for reading any two known totals separated by $h$ with equal priors,

$$
p_*=\frac{1-\sqrt{1-\exp(-h^2/L)}}2 .
$$

Here visibility is twice the absolute corrected off-diagonal source entry for a balanced pair, after averaging all results. Binary accuracy is assessed separately on definite totals. The receiver uses no source measurement. These are asymptotic optima with unrestricted energy.

## 1 · One removable direction

Write the splitter output in each gap as $\sqrt{\eta_j}\,a+\sqrt{1-\eta_j}\,e_j$ and the lost mode as $\sqrt{1-\eta_j}\,a-\sqrt{\eta_j}\,e_j$, for memory $a$ after that kick. At the lost outputs the initial memory has coefficient vector $v_j=\sqrt{t_j-t_{j+1}}$. The difference of displacement waveforms is $g_j=v_jH_j/\sqrt t$, since every earlier kick has the same gain by the time it reaches this gap. A real orthogonal change of lost coordinates separates $v/\sqrt L$ from its orthogonal complement. Before kicks every perpendicular output is pure vacuum and factors from all other systems, even when the initial memory is entangled. After kicks these modes are pure coherent records with squared separation

$$
\|g_\perp\|^2=\min_b\|g-bv\|^2=R .
$$

They are inaccessible. Tracing them out multiplies the branch cross term by their overlap. All other measurements and phase corrections contribute at most one in modulus by Cauchy–Schwarz on branch probabilities, as in [48B](quietsum-proof.md). This proves the obstruction. The collected mode alone has the ordinary attenuation law of transmission $t$ followed by displacement $z$, so the independent [47U coherent simulation](lostdial-proof.md) gives the stated error floor using position spacing $\sqrt{2/t}\,h$ before attenuation.

## 2 · Simultaneous approach to both limits

Prepare memory $a$ and partner $b$ in a two-mode squeezed vacuum of mean excitation $n$ each. For the final memory $c$ set $k=\sqrt{tn/(1+n)}$ and use the two commuting output modes of the inverse squeezer

$$
s=(c-k b^\dagger)/\sqrt{1-k^2},\qquad f=(b-k c^\dagger)/\sqrt{1-k^2}.
$$

The [47U decoder](lostdial-proof.md) gives $s$ pure coherent amplitude $z/\sqrt{1-k^2}$, hence factorization on every definite history. Use the optimal binary measurement on $s$. Its squared separation tends to $h^2/L$. The other retained mode $f$ shifts by $-kz/\sqrt{1-k^2}$, identical for equal totals.

Before shifts, $f$ and the parallel lost mode $d$ have momentum variances $W=1/2+nL$ and covariance $B=-\sqrt{nL(1+nL)}$. For example $d=\sqrt L\,a-\sqrt t\,e$ for the effective vacuum $e$ in $c=\sqrt t\,a+\sqrt L\,e$. Substitution uses $\operatorname{Cov}(P_a,P_b)=-\sqrt{n(1+n)}$ and gives these entries directly. The joint momentum law is Gaussian, with $\operatorname{Var}(P_d\mid P_f)=W-B^2/W=1/(4W)$.

A real shift $g$ multiplies a momentum wavefunction by $e^{-i\sqrt2 gP}$. Measure $P_f=y$. The parallel lost shift difference is $g_\parallel=\sqrt{L/t}\sum_jp_jH_j$. Conditioning gives phase $-\sqrt2g_\parallel By/W$ and modulus $\exp[-g_\parallel^2/(4W)]$ from the Gaussian characteristic. Invert the phase on the source, using the same linear functional of **each** history, controlled by the observed $y$. This requires access to the history operators but no knowledge of the superposition. The $s$ measurement gives the same statistics and state factors on both alternatives for equal totals. Thus

$$
V_n=\exp\left[-\tfrac12\left(R+\frac{g_\parallel^2}{1+2nL}\right)\right].
$$

This proves the claim. Omitting feedback instead gives exponent $-R/2-Wg_\parallel^2$. Increasing the seed energy can make the raw visibility worse. No optimality claim at fixed $n$.

## 3 · Where the minimum lives

Let $u_i=(1-t_i)/L$. For a single amount $A$ moved from $i$ to $k$, the difference of running sums is constant on the intervening gaps. With $x=|u_i-u_k|$,

$$
R=A^2(L/t)x(1-x).
$$

The endpoints are equivalent only after the constant direction has been removed. The centered indicators of initial intervals have inner product $\min(u,v)-uv$, the [Brownian bridge kernel](sumloop-protocol.md). No stochastic trajectory is assumed. For arbitrary differences $r_i=q_i-q'_i$ of zero sum this is also a minimum on a circle. Put a point source $r_i$ at each $u_i$, identifying 0 with 1. The periodic flux with derivative $\sum_i r_i\delta_{u_i}$ is the running sum plus any constant, so its least squared integral is exactly $Rt/L$. The offset and the minimum have a physical origin in which field the initial oscillator can hide.

For any two nonnegative histories of total $A$, $R\le A^2 L/(4t)$ by convexity in both distributions and the single-amount formula. If the gaps are all lossless, the shifts commute and add exactly, no record escapes, and a [finite ruler](foldedruler.md) distinguishes a discrete ladder perfectly. With one leaking gap $R=0$ for every pair but $p_*>0$. With several actual leaks and a kick between them, some pair has $R>0$. Equal net transmission alone therefore cannot determine disturbance. Uncompensated kicks, complex noncommuting shifts, monitoring lost modes and active intermediate control change the problem. At fixed total loss, the two-terminal work and the stored excitations still need to be supplied. The labels are amplitudes, not energy quanta.
