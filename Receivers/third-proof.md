# 32G · A finite test of a largest-component response

[Reader's explanation](third.md) · [Precedent and scope](third-protocol.md) · [Frozen comparison](third-design.md) · [Code](third.py)

## Models

Normalize by the complete incident energy. In the classical hypothesis each pulse has an arbitrary complex unit vector $z=(A,B,C)$ before an independent basis switch $U$. Identifying vectors differing by global phase changes nothing. For $a_i=|(Uz)_i|^2$, moving the whole unit to $i$ requires at least $1-a_i$ in incoming transfers. Direct transfers attain the bound in the accounting model. No speed, dissipation, interaction or source of a universal unit is supplied. Minimizing the transfer selects any one largest component. The response can depend on the full basis. All probabilities below are unconditional.

For a photon in A, passive lossless optics gives output state $\sum_i U_{i1}|1_i\rangle$. The quantum port probabilities are $|U_{i1}|^2$. Vacuum, loss, double inputs and dark events are addressed below. Both models use the same mode transformation. A change of coordinates acting on the field and the optics together leaves all predictions invariant.

## Finite implication

Write $h=.1$, $g=\sqrt{.99}$, $X=|A|^2$, $Y=|B|^2$, $Z=|C|^2$, $S=X+Y=1-Z$. Use the following two families of output amplitudes, with the designated port first.

$$
(hA+gB,\ gA-hB,\ C),\qquad
\left(y,\frac{A+e^{ik\pi/16}w}{\sqrt2},\frac{A-e^{ik\pi/16}w}{\sqrt2}\right)
$$

$$
y=(3B+i^j C)/\sqrt{10},\quad w=(-B+3i^j C)/\sqrt{10},
\qquad j=0,\ldots,3,\quad k=0,\ldots,15 .
$$

Rows are orthonormal. Let each actual normalized energy used to select a winner differ from its nominal value by at most $\epsilon=.001$. The deviations may be correlated, state dependent and different in each setting. No statistical averaging over them is used.

1. If the first test port can win, it trails any other nominal port by at most $2\epsilon$. Its nominal share is at most $S$, so $Z\le.501$. Its difference from the second output is
   $D=(1-2h^2)(Y-X)+4hg\operatorname{Re}(\bar A B)$. At $r=Y/S$ this is at most
   $S[(1-2h^2)(2r-1)+4hg\sqrt{r(1-r)}]$.
   The bracket increases up to $r=.5$ and at $.398$ is below $-.00510$. Since $S\ge.499$, every $r\le.398$ gives $D<-.00254$, impossible. In the ideal case $Z\le.5$ and the zero of the bracket on the lower half is $.5-hg>.4$.
2. For some $j$ the relative phase is within $\pi/4$ of constructive interference, including the trivial case of a zero amplitude. Thus $P=|y|^2$ satisfies
   $$
   P \ge .9Y+.1Z+.6\sqrt{YZ/2}
   \ge .9b(1-Z)+.1Z+.6\sqrt{bZ(1-Z)/2}
   $$
   with $b=.398$. This last function is concave on the interval. Its endpoint values are $.3582$ and above $.36266$, hence $P\ge.3582$. Ideally $b=.4$ gives $P\ge.36$.
3. Choose the relative phase of $w$ within $\pi/32$ of quadrature with A, modulo $\pi$. If either amplitude vanishes any $k$ works. The two remaining energies have maximum at most
   $$
   \frac{1-P}{2}+|A||w|\sin(\pi/32)\le\frac{1-P}{2}(1+\sin(\pi/32)).
   $$
   The first port's nominal lead is at least $.0058462$, strictly greater than $.002$. Its actual lead remains positive. A first attempt with $b=.395$ guaranteed only $.001664$ and could not certify the chosen tolerance.

For every field on which the first test outcome is possible, at least one probe forces its first outcome. This is a pointwise cover by 64 sets of incident states. Integrate over the one common probability law, including any shared randomness, and use the union bound. Independent local randomization cannot undo a strict win. Denoting the routing probabilities by $t$ and $q$ (uniformly pooled probes),

$$
t\le\sum_{j,k}q_{jk}=64q .
$$

Photon probabilities give $.01>0$. No assumption of noncontextual values for individual projectors enters. If the ensemble depends on the switch, the common measure is lost. For exact optics the excess movement above the minimum, summed over the test and all probes, must average at least $.002(t-64q)_+$ for a pure-wave mechanism that sometimes chooses a smaller component. Indeed, on a test selection either its deficit exceeds .002 or a probe leads by more than .002. In the latter case failing to choose that probe port incurs the deficit. Integrate using any coupling of potential responses at fixed field. With the ideal photon rates this gives at least $0.00002/65$ per uniformly selected setting. The bound is conservative.

### Check against the continuum cutoff

If every basis with a dark first port for A has zero first-port probability, any point in the support of a pure-wave distribution must satisfy $X\ge2/3$. Otherwise align that dark vector with the B,C part of the support point. It has share $1-X>1/3$. Split A equally with the remaining empty direction, so the dark port wins strictly on an open neighborhood of the point, a contradiction. This completes the cutoff argument in [Rudolph, §III](https://arxiv.org/pdf/quant-ph/0608120) for arbitrary measures. It avoids unions of uncountably many null sets. For $X\ge2/3$ one has $Y/S\le1/3$, so the test cannot win when $.5-h\sqrt{1-h^2}>1/3$ and $0<h<1/\sqrt2$. Equality requires attention to ties. The finite proof avoids that boundary.

### Mixtures and almost-everywhere rules

For an unresolved pulse with normalized coherency matrix $G$, the port energies are the diagonal of $UGU^\dagger$. At $G=I/3$ all are equal. Drawing the winner with probabilities $|U_{i1}|^2$ is legal if choices among ties are free. Each choice now moves $2/3$ of a unit. This example requires an extra rule. If the leading eigenvalue is $1-\delta$, replacing $G$ by a leading eigenvector projector costs at most $\delta$ in each normalized energy, by spectral decomposition. The **sum** of this allowance and other errors must be within .001 for the finite proof.

For a Haar-random basis and any fixed pure field, the three powers are uniform on the simplex. Inclusion and exclusion gives the known harmonic-number result

$$
E\max_i a_i=\int_0^1[3(1-x)^2-3(1-2x)_+^2+(1-3x)_+^2]\,dx
=11/18 .
$$

The minimum mean moved is $7/18$. Convexity of the maximum bounds any mixture by the same mean maximum. Equality requires a common maximizing index for all positive spectral components almost everywhere. Two orthogonal eigenvectors have different strict maxima on an open neighborhood of the eigenbasis. Hence a minimum mean over all settings and all ensembles implies purity almost surely and the largest-output rule for almost every field–basis pair. This uses [Wiseman, Jones and Doherty, Eqs. 14–15](https://arxiv.org/pdf/quant-ph/0612147) for context. Physical transfer inefficiency can only increase cost.

Isolated programmed exceptions in the 65 settings have zero Haar cost. To address that weaker, average-only premise, independently thicken **each** nominal matrix to a conditional Haar ball with $\|\tilde U-U\|_{\rm op}<.0004$. The per-port energy change is at most .0008 by the difference of squares. Each measure is absolutely continuous relative to Haar. By Fubini for almost every field, the minimizing response holds almost surely for each of these 65 choices. The same cover works throughout those balls. Quantum test probability is at least $(.1-.0004)^2$ and each probe probability at most $.0004^2$. Thus the inequality still fails. This is a mathematical extension. Sampling only random phases from a lower-dimensional set does not justify the Haar step.

## Statistical comparison

One launch has a fixed gate and one three-bit record. Reset the detectors to readiness before choosing the next independent launch. In the design, loss includes collection, registration and the chosen common time window. With $n$ identical photons in A, one input mode and linear optics give multinomial counts. Each photon is registered independently with probability $\eta=.96$, and each pad has an independent dark probability $d=.000002$. With $x$ the ideal first-port probability, only detector 1 reports with probability

$$
(1-d)^2[(1-\eta+\eta x)^n-(1-d)(1-\eta)^n] .
$$

This follows by excluding hits on both rivals then subtracting complete silence. The solver independently enumerates all paths, lost photons and dark bits for $n=0,1,2$. It draws the 64 route totals multinomially, then samples each route's eight records, equivalent to individually interleaved independent launches under stationarity. Every route's counts receive simultaneous 99% binomial prediction intervals by Bonferroni over $6\times65\times8$ cells conditional on the route totals. These are simulation checks, separate from the single decision.

Let $p_T,p_Q$ be measured sole-hit probabilities. Require the probability of a registered sole probe hit conditional on **each forced win** to be at least .95. Count false test flags and any exceptions including selection bias, after propagating them to the test side, against a total additive allowance of .0005. Then

$$
p_T\le.0005+64p_Q/.95 .
$$

For example a missing probe probability $\beta$ beyond the efficiency guarantee can cost $64\beta/.95$ from this allowance. A route-independent *average* efficiency of .96 gives no such guarantee. Selective suppression of all rare forced events can defeat the test.

Use the [registered sample sizes and conjunction](third-design.md). With iid trials per arm, if $p_T\le.0048$ the false rejection probability is bounded by the upper test binomial tail at 225. Otherwise $p_Q\ge.95(.0048-.0005)/64$ and use the lower probe tail at 12. The larger bound is $1.84\times10^{-5}$. At $p_T\ge.009$ and $p_Q\le10^{-5}$ the missed rejection probability is at most .003017 by a union bound. See [tails](third-size.csv). These probabilities assume certified nuisance bounds. Reserve the remaining error budget under 1% for any joint calibration failure, or withhold the inference. A one-sided exact upper bound with zero false flags in 20,000 independent representative gates at failure probability .001 is $1-.001^{1/20000}<.000346$. That check alone cannot certify state-dependent efficiency or all exceptions.

Calibrate the complex transfer matrices with independent basis inputs and coherent pairs in two relative phases, including mode leakage and total energy. Bound the operator norm of each actual minus nominal port projector, including uncertainty, for the uniform .001 guarantee. Independently check preparation purity, polarization and spectral match, photon number, dark records, gate jitter, recovery, path-dependent collection and response across the admitted fields. The .001 routing tolerance alone does not promise the much smaller quantum dark rate needed for power. Independent bounds on stray light and settings are essential. There is no remote choice, accepted-subset conditioning or Bell conclusion.

## Stress tests and limits

[Challenge table](third-challenge.csv) compares direct complex matrix propagation on two meshes, including duplicated poles, with two fresh random samples. The large iid run includes 53,567 possible test fields at .10 and no misses. The .08 holdout has no misses. Mesh counts are deterministic. A [real edge construction](third-edge.csv) takes $Z=0$ and $Y=.5-h\sqrt{1-h^2}+.0001$. At .15 and .20 all probes lose even though the test wins. The .15 failure evades both grids. No inference was selected among angles. Two [Haar checks](third-haar.csv) use normalized complex Gaussians and two ordered uniform cuts with simultaneous 99% Hoeffding radii. Neither sampling test establishes the theorem.

The proof concerns one unit and three resolved paths. It rejects one rule for selecting a paid port. It neither derives that unit nor rules out arbitrary contextual responses, general optical waves, history-dependent selection, or the residual-share race.
