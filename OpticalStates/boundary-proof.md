# 36D · A sharp logarithmic limit for a harmonic boundary

[Physical picture](boundary.md) · [Finite comparison](boundary-check.md) · [Literature and design](boundary-protocol.md)

## What changes when a time history has all its harmonics?

Use a single traveling bosonic field on a circle with period $\mathcal T$. Count one independent mode per positive harmonic. Real negative-frequency coefficients are conjugates. Subtract vacuum energy and omit any zero mode. Put $\omega_0=2\pi/\mathcal T$ and use $a\omega_0$ as the unit of energy. For an occupation list $i=(m_1,m_2,\ldots)$ the dimensionless energy is
$$
 n_i=\sum_{j\ge1}j m_j.
$$
The usual free-field quantum assumption supplies the orthogonal occupation lists. The [boundary minimum](../ActionScale/boundary-proof.md) by itself supplies no such list. We extend the calibrated optical description to its separable oscillator completion as a physical assumption. No continuum density of states, second polarization or gravitational area postulate enters.

There are $P(n)$ lists at energy $n$, the integer partition number. By the [Hardy–Ramanujan formula](boundary-protocol.md),
$$
 P(n)\sim \frac{e^{K\sqrt n}}{4\sqrt3\,n},\qquad K=\pi\sqrt{2/3}.
$$
For two ordinary channels let $\delta_\Omega$ be their joint output trace distance on one fixed probe with a reference, and $D_E$ the supremum on inputs with sent mean **energy** at most $E$ and arbitrary spectator, as [in 36C](probe-proof.md). Define
$$
 R_\Omega(E,\epsilon)=\sup_{\Phi,\Psi:\delta_\Omega\le\epsilon}D_E(\Phi,\Psi).
$$
Allow all channels, in particular unitaries reversing a sign on one specified list. Assume access in principle to joint tests in the trace-distance definition. No assertion that these are easy to implement.

**Sharp asymptote.** For fixed $E>0$, any fixed sent-arm budget $B>0$ and $L=\log(1/\epsilon)$,
$$
 \lim_{\epsilon\downarrow0} L\inf_{\Omega:\,\langle n\rangle\le B} R_\Omega(E,\epsilon)=K\sqrt E. \tag{1}
$$
One fixed pure pair attains this limit, even though the infimum would allow choosing a new probe for each precision. Choose any strictly positive energy weights $w_n$ with mean at most $B$ and $-\log w_n=o(\sqrt n)$, for example a normalized inverse cube with extra mass moved to vacuum as necessary. Give **each** list at energy $n$ the probability $p_i=w_n/P(n)$ and use $\sum_i\sqrt{p_i}|i,i\rangle$. Use the same calibrated basis on both sides. This is a coherent entangled input.

A pure thermal pair with $p_i=e^{-b n_i}/Z_b$ per list, $b>0$, instead satisfies
$$
 R_{\rm thermal}(E,\epsilon)\sim\sqrt{2b E/L}. \tag{2}
$$
These are worst-case guarantees. No fixed probe including a mixed one can give a positive power of $\epsilon$ for this task. The allowed signal mean and the probe budget play different roles.

## Lower bound with one phase change

For every probe, some pattern $i$ in the shell $n$ has marginal weight $p\le1/P(n)$. Compare the identity with $I-2|i\rangle\langle i|$. On a purification of the probe the inner product is $1-2p$, so its trace distance is $2\sqrt{p(1-p)}$. Discarding purifying registers can only reduce it. Thus $2/\sqrt{P(n)}\le\epsilon$ suffices. With any fixed $\eta>0$ take
$$
 n=\left\lceil\left((2+\eta)L/K\right)^2\right\rceil .
$$
The inequality holds for all sufficiently large $L$, uniformly over probes. On the dedicated signal $\sqrt{1-E/n}|0\rangle+\sqrt{E/n}|i\rangle$, valid for $n>E$, the distance is $2\sqrt{(E/n)(1-E/n)}$. Multiply by $L$ and let $\eta$ decrease to zero for the lower bound in (1). For the thermal pair use $n=\lceil(2+\eta)L/b\rceil$ and the actual per-list weight. This gives the lower constant in (2). Coherence with vacuum matters. A device that only changes a classical flag at that level would give an effect proportional to $E/n$.

## Upper bound with two cutoffs

For either proposed pure pair put $c(h)=-\log\min_{n_i\le h}p_i$. At finite integer cutoffs $0\le m<h$ we claim
$$
 R_\Omega(E,\epsilon)\le\min\left\{1,\
 2\sqrt{\frac E{h+1}}+\frac E{m+1}
 +2\epsilon\,e^{[c(m)+c(h)]/2}\right\}. \tag{3}
$$
A single inverse on the whole low-energy block would cost $e^{c(h)}$ and miss the leading constant.

Purify any trial signal together with its spectator, and split its column into $u,v,w$ at energies $[0,m],(m,h],(h,\infty)$. Set $x=u+v$. Compare the full projector with $xx^\dagger$, leaving $x$ unnormalized. Their trace-norm difference is at most $2\|w\|$ by writing the difference as two dyads. Each channel is trace-norm contractive, so the half-norm of the difference of their actions on these omitted terms costs at most $2\sqrt{E/(h+1)}$. The block $vv^\dagger$ costs at most $\|v\|^2\le E/(m+1)$.

There remain $u x^\dagger$ and $v u^\dagger$. For a column $y=\sum_i|i\rangle y_i$ supported up to $j$, define the reference filter $S_y|i\rangle=y_i/\sqrt{p_i}$ on the support and zero elsewhere. Then $(I\otimes S_y)|\Omega\rangle=y$ and $\|S_y\|_{\rm op}\le e^{c(j)/2}\|y\|$. Each rectangular term is obtained by using these operators on opposite sides of the probe projector. The operation on the signal commutes with the reference operators. The trace-norm inequality for a product bounds each term by $\epsilon e^{[c(m)+c(h)]/2}$ in output half-norm. The filters are used as an algebraic bound. We do not require noncontractive filters in the laboratory. This proves (3).

For the inverse-cube pair, or the broader $w_n$ above, $c(h)=K\sqrt h+o(\sqrt h)$ by the partition asymptote, including after taking the running maximum. Choose
$$
 h=\left\lfloor\left((2-\eta)L/K\right)^2\right\rfloor,\quad
 m=\lfloor h^{3/4}\rfloor,\quad 0<\eta<2 .
$$
Then $c(m)=o(L)$, the last term of (3) is exponentially small and $E/(m+1)=o(1/L)$. The first term times $L$ tends to $2K\sqrt E/(2-\eta)$. Send $\eta$ to zero. This gives (1). In the thermal case $c(h)=bh+\log Z_b$. Taking $h=\lfloor(2-\eta)L/b\rfloor$ and the same power for $m$ proves (2).

## Domain and ways to break the conclusion

The same bounds apply whenever a discrete spectrum with a vacuum has finite shells at all sufficiently large integer energies and $\log P(n)\sim K n^\beta$, $K,\beta>0$. With slowly decaying shell mass satisfying $-\log w_n=o(n^\beta)$, replace the leading expression in (1) by $R\sim2\sqrt E(K/(2L))^{1/(2\beta)}$. This follows by choosing $h,n$ with power $1/\beta$ above. A different density of states changes the rate.

* A hard cutoff in **frequency** retaining $d$ positive harmonics leaves polynomial multiplicity. Weighted occupation lies between total occupation and $d$ times that total. The [36C exponent](probe-proof.md) is again available. A hard cutoff on total energy instead gives a finite space with a linear guarantee for faithful pairs.
* If physical signals still occupy a mode omitted from the reference, the corresponding phase reversal may be completely invisible. If an oscillator with unbounded occupation at zero cost is retained, infinitely many mutually orthogonal zero-energy states exist. For any probe select one with arbitrarily small weight. A balanced superposition with a different zero-cost state detects its reversal perfectly. No vanishing modulus then exists.
* If phase between energy sectors is unavailable, the simple balanced signal test needs another coherent reference. A spectator can also carry complementary energy so the two alternatives have the same total. Its energy is not charged by this criterion. Dephasing a diagonal pair entirely makes it insensitive to every diagonal sign, including at low energy.
* Restricting device locality in frequency, bandwidth, permitted nonlinearities or available stable memories can exclude individual pattern reversals. Even though these unitaries conserve energy, their laboratory cost is not bounded here. Neither a classical record of powers nor a single interference exposure supplies the assumed joint trace distance.
