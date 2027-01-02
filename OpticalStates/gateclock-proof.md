# Clock support versus two different implementations of a switch

[Reader](gateclock.md) · [Checks](gateclock-check.md) · [Literature and protocol](gateclock-protocol.md)

### Records and resources

Take the [integer table](gateclock-target.csv) as a new exact finite specification. Normalize its two amplitude columns together by their Euclidean norm. These are rounded Fourier coefficients on orders $-4,\ldots,4$ from the [53M trial](onehump.md). Choose a carrier above four steps. The truncation and new normalization define a different target, with no assertion about its instantaneous unitarity or budget. Reindex orders by $j=0,\ldots,8$ above the lowest tone. Let $s_j$ be the second-path amplitudes, $p_j=s_j^2$ and $P=\sum p_j$. For the output second-path block $\rho$, define
$$C_r=\Re\sum_j\rho_{j,j+r},\qquad S_r=(P-C_r)/2.$$
These are cosine moments and unconditional readings of $(1-\cos r\theta)/2$ for the usual temporal field of [53O](spectralprice-proof.md), using a separate calibrated reference. The target has $C_1=-.13229476\ldots$ and $C_2=-.05387727\ldots$.

Initially the light is in one definite path and frequency. Work in energy steps $\hbar\Omega$. The driver has coherence within $d$ consecutive levels, with an arbitrary elevation and enough unoccupied levels below and above. Other input ancillas are stationary and independent. More generally allow mixtures of inputs supported in such energy intervals, counting **all** initial time references in the interval condition. The apparatus conserves total energy. Trace out everything except the outgoing light before readout. The timing standard does not participate in the interaction. We count the width of initially available coherent energies, not the total dimension or total energy of the equipment.

### Same amplitudes in each occupied energy sector

Write the desired optical amplitudes as $x_{aj}$. For initial drive state $\sum_t b_t|J+t\rangle$ use the [standard shift construction](gateclock-protocol.md) on the specified source,
$$|{\rm in},J+t\rangle\ \longmapsto\ \sum_{aj}x_{aj}|a,j\rangle|J+t+j_{\rm in}-j\rangle.$$
Unused vectors can be completed to a unitary within each total-energy sector. This is a finite single-use restriction, with $J$ large enough. All path spectra are unchanged. The $r$-th off-diagonal is multiplied up to conjugation by $\sum_t\bar b_t b_{t+r}$ with zeros outside the occupied interval. This is also the Fourier moment of the classical random time origin with density $|\sum b_t e^{it\theta}|^2$ relative to normalized measure. Consequently direct classical phase jitter can make the same records.

The maximal adjacent overlap is $\cos(\pi/(d+1))$. Phase alignment and the tridiagonal matrix with $1/2$ above and below the diagonal give the normalized top eigenvector $b_t=\sqrt{2/(d+1)}\sin(\pi(t+1)/(d+1))$. Convexity extends the bound to mixtures. No finite $d$ exactly reproduces a nonzero first moment of the specified real target under this **fixed coupling**.

### Allow the coupling to depend on the drive energy

Trace out the final driver in an energy basis. Every resulting unnormalized pure optical part is supported on at most $d$ consecutive tones, since fixing the final driver energy offsets the input interval by a constant. This remains true with degeneracies. Conversely any ensemble of such parts $v_{\ell,a,j}$ is realizable when the driver preparation and interaction may be chosen together. Write $a_\ell$ for the first tone of its assigned interval and set
$$\beta_t^2=\sum_{\ell,a}|v_{\ell,a,a_\ell+t}|^2,\quad 0\le t<d.$$
For each nonzero $\beta_t$ map the corresponding source basis vector to
$$\sum_{\ell,a}\frac{v_{\ell,a,a_\ell+t}}{\beta_t}
|a,a_\ell+t\rangle|J+j_{\rm in}-a_\ell,\ell\rangle.$$
These are normalized vectors of distinct total energy, with $\ell$ an orthogonal flag. Complete within each sector. Input amplitudes $\beta_t$ give exactly the ensemble after tracing. This construction can consume the clock, requires suitable unused states and makes no channel claim for other source inputs.

### Sharp test for two levels

Each side part now has at most one edge. Use weights $w_j>0$ satisfying $w_jw_{j+1}\ge1$. Young's inequality on each edge gives
$$|C_1|\le\tfrac12\sum_j w_j p_j.$$
For this table, group the nine tones into triples with centers $i=1,4,7$. Put $b_i=p_{i-1}+p_{i+1}$, $w_i=\sqrt{b_i/p_i}$ and $w_{i\pm1}=1/w_i$. Both intergroup edges obey the condition as checked by integer ratios. Thus the upper bound is $\sum_i\sqrt{p_i b_i}=.10991986\ldots$. It is attained by assigning to each neighboring tone $k=i\pm1$ one two-tone part with squared amplitudes $p_k$ at $k$ and $p_i p_k/b_i$ at the center, in opposite phase. Straight-path bins are separate singletons. The largest middle reading is .30460750 to eight decimals.

### Exact first match with three levels

Use center triple $3,4,5$. Take two parts proportional to $(\sqrt{p_3},\mp\sqrt{p_4},\sqrt{p_5})$ with squared prefactors $(1\pm r)/2$ where $r=-C_1^{\rm target}/(2\sqrt{p_3p_4})\in(0,1)$ and $p_3=p_5$. All remaining masses are singletons, or paired across paths at the same frequency. This gives the target spectrum and first gate exactly. The second moment is $+p_3$ instead of the target negative value. Thus $d=3$ is minimal for the first test. This example alone says nothing about the best possible **joint** two-gate fit.

An even smaller contrast of assumptions is the two-tone amplitude matrix with rows $(1,1)/2$ and $(1,-1)/2$. Variable coupling can transfer an initial two-level superposition entirely to the wave. Exact first-gate equality again fails for every finite width under the shift construction.
