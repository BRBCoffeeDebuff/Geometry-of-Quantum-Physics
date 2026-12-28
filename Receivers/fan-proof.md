# 32M · The optimal pair of unmatched exits

[Plain-language version](fan.md) · [Screen and design](fan-protocol.md) · [Solver](fan.py)

## Exact question

The reference amplitudes in three paths are $c=(a,a,b)$, $a=\sqrt{p/2}$, $b=\sqrt{1-p}$, $0<p<2/3$. Calibrate phases into the path coordinates. After the pulse reaches the shared plane, an independent fair bit selects one of two settings.

* Direct reads three pads. Success means one of the first two (blue) wins.
* Return collects the component along $c$ in a matched exit and sorts its orthogonal complement into two adjustable exits. Divide only the matched exit equally over $k$ pads using $k-1$ independently empty inputs. Success means a matched daughter wins.

In the classical account each path contains a vector of unresolved modes. All see the same passive unitary. Normalize a nonzero wave to total power one. Only the ordering matters. Assume the receiver awards one payment to a largest final energy, with no restrictions on its choice among ties. Every admitted pulse must have one common input before the setting. Its history, distribution, purity and phase are free. Empty launches with no false reports cannot increase success. If the rule were allowed arbitrary post-switch changes of the field before comparing the pads, this would be a different experiment.

**Threshold.** Some choice of the two unmatched directions prevents both successes on the same wave if and only if
$$
\frac{b-a}{b+2a}>\frac1{\sqrt k},
\quad\text{or equivalently}\quad
p<\frac{2r^2}{1+2r^2},\qquad r=\frac{\sqrt k-1}{\sqrt k+2}.
$$
This optimizes the completion for the stated reference and subdivision. It is not a universal lower bound on the size of every possible optical apparatus.

## Construct the sorter

Use the real orthogonal matrix
$$
S=\begin{pmatrix}
a&a&b\\
(1+b)/2&(b-1)/2&-a\\
(b-1)/2&(1+b)/2&-a
\end{pmatrix}.
$$
Its rows give the matched vector $t$ and the two unmatched vectors $u,v$. Write $T=\|t\|$, $R=\max(\|u\|,\|v\|)$ and the original three input vectors as $y_1,y_2,o$. Since $S=S^T=S^{-1}$,
$$
o=bt-a(u+v),\quad
y_1=\frac{a}{b}o+\frac{1+b}{2b}u+\frac{1-b}{2b}v ,
$$
and $y_2$ swaps $u,v$. The last two coefficients are nonnegative and sum to $1/b$. Thus
$$
\|o\|\ge bT-2aR,\qquad
\max_j\|y_j\|\le \frac{a}{b}\|o\|+\frac{R}{b}.
$$
If blue can win then $(b-a)\|o\|\le R$, so $(b-a)T\le(b+2a)R$ using $b^2+2a^2=1$. If a matched daughter can win then $R\le T/\sqrt k$. If $T=0$, a matched win is impossible for a nonzero pulse. Otherwise the strict threshold gives a contradiction. The choice $t=1$, $u=v=(b-a)/(b+2a)$ makes all three direct amplitudes equal and attains the critical ratio. At equality a favorable tie works on both sides.

## Why no complex rotation can improve it

Let $W$ have two orthonormal columns completing $c$ and write an input as $ct+W(u,v)^T$. Let $w_j$ be row $j$ minus the orange row of $W$ for $j=1,2$. If
$$
L=\max_j\|w_j\|_1\ge\sqrt{k}(b-a),
$$
choose $t=1$ and let each unmatched amplitude have modulus $(b-a)/L$, with phase opposite to the argument of its corresponding coefficient in the maximizing row. A zero coefficient imposes no phase requirement. Then $y_j=o$ exactly as complex numbers. Either that blue exit ties orange or the other blue exit exceeds both. Each residual is at most $1/\sqrt k$, allowing a matched win. This counterexample uses just one coherent component.

It remains to prove $L\ge b+2a$ in every completion. From $WW^\dagger=I-cc^\dagger$, each $w_j$ has squared length $s=2-(b-a)^2$ and their inner product is $s-1$. The normalized overlap is $\rho=(s-1)/s$ between zero and $1/2$. For unit two-component vectors $\xi_j=w_j/\sqrt s$ let $n_j$ be their Bloch vectors. In any basis with axis $e$,
$$
\|\xi_j\|_1^2=1+2|\xi_{j1}\xi_{j2}|=1+\sqrt{1-(e\cdot n_j)^2},
\qquad n_1\cdot n_2=2\rho^2-1 .
$$
This is the same minimax geometry as [set coherence, Eqs. (6) and (8)](https://arxiv.org/pdf/2010.10406). The smaller of the two squared projections onto $e$ is bounded by their mean. Its largest possible mean is the largest eigenvalue of $(n_1n_1^T+n_2n_2^T)/2$, namely $1-\rho^2$. Hence at least one square root is at least $\rho$, so
$$
L^2\ge s(1+\rho)=3-2(b-a)^2=(b+2a)^2.
$$
This proves necessity. In particular $k=1$ cannot work and $k=2$ works for $0<p<.02859547\ldots$. The [threshold table](fan-data.csv) includes the held-out $k=5$ and equality checks. A switch that changes only the labels of the matched detector does not implement the required subdivision.

## Error margin for six pads

Set $k=4,p=.08$. Then $a=.2$, $b=\sqrt{.92}$. At both settings assume every pad amplitude **norm** is within $\epsilon=.010$ of its ideal value in units of the incident wave norm, including any extra-mode leakage. This is not a .010 tolerance on energy. If a divided matched pad and a direct blue pad could both win, the previous inequalities weaken to
$$
(b-a)T\le (b+2a)R+2\epsilon,\qquad R\le T/2+2\epsilon.
$$
The first follows by replacing the required blue norm by $\|o\|-2\epsilon$. Since $1=T^2+\|u\|^2+\|v\|^2\le T^2+2R^2$, the second implies $T>.75$. Combining them would require
$$
[b-a-(b+2a)/2]T\le 2\epsilon(1+b+2a).
$$
The left side exceeds .0596 and the right is below .0472. No simultaneous win is possible. The independent coin therefore caps the probability at one half for every common distribution. It is attained in ideal detection by using the reference itself, which always wins on return and always loses on direct readout.

**Remove one assumption.** In the unoptimized basis use residuals along $(b/\sqrt2,b/\sqrt2,-\sqrt p)$ and $(1/\sqrt2,-1/\sqrt2,0)$. The [constructed field](fan-adversary.csv) has $R/T=.45509$ and permits both wins. For the optimized basis supply $t=1,u=.572,v=.568$ at the sorter's output, and choose an additional coherent auxiliary vector of norm .1 aligned with the last three entries of a conjugated row of the balanced four-port Fourier splitter. Then one specified daughter reaches amplitude $.5+.1\sqrt{3/4}$, exceeding .572, while direct blue already wins. The [auxiliary example](fan-leak.csv) costs .60613% of the three-path signal energy, beyond the tolerance. It is an example, not a proved minimum. A switch known in advance can also choose different inputs to win both queries.

## One unconditional score

The conventional one-photon comparator is $c$ with vacuum in the auxiliary inputs. Direct probabilities are $.04,.04,.92,0,0,0$. Return probabilities are $.25,.25,.25,.25,0,0$. Ideal mean success is $(1+p)/2=.54$. The comparator needs no hidden optimization. Keep six ready detectors in both settings, and count a sole hit in pads 1–2 on direct or 1–4 on return. All other records count zero. Detector failure on a true win cannot promote it. Allow up to .005 additive credit from false reports, incorrect assignments, compromised fields, calibration exceptions or imperfect coin independence. This gives a measured null ceiling .505 without conditioning on hits. The registered rejection threshold is 33,489 out of 65,536 iid trials. [Binomial tails](fan-size.csv) give size .001074 or less, and miss .001048 or less at a mean of .517. Reserve the remainder of .01 for calibration failure.

For $j$ photons in one input mode with registration probability $\eta=.96$ and independent dark chance $d=.000002$ per pad, each sole event of ideal port probability $x$ has probability
$$
(1-d)^5[(1-\eta+\eta x)^j-(1-d)(1-\eta)^j].
$$
The script enumerates all paths, losses and dark bits, then generates [every pattern](fan-counts.csv). A 99% simultaneous binomial prediction check covers seven models, two choices and 64 patterns conditional on setting totals. Unconditional [simulated scores](fan-test.csv) include vacuum, 1% pair and 1% empty contamination and two deliberately broken controls. The latter two contamination scenarios fall below the designed .517 power point despite passing in the simulations. The illustrative simultaneous-win controls specify the paid labels, not a new intrinsic detector model.

Independently calibrate the full complex matrices over admitted modes, including losses and delay, using reference pairs and single inputs. A row operator error plus the total amplitude that auxiliary inputs can contribute to that row bounded by .010 suffices by the reverse triangle inequality. A mean auxiliary power does not certify this on every pulse. Cover exceptional low signal, dark frames, compromised sources and mode mismatch in the bias. Check timing isolation, unannounced switch decisions, detection efficiency, higher photon numbers, dark gates, false labels and recovery. A local oscillator or timing channel that supplies a different field or exposes the choice invalidates the comparison. All trials including misses must remain in the denominator.

[Direct propagation](fan-waves.csv) uses normalized complex multicomponent fields and a separate coherency-matrix contraction. [Grids](fan-mesh.csv) vary the two effective parameters of a complex residual basis after removing output phases. [Independent differential evolution](fan-optimal.csv) minimizes the largest row norm with no analytic optimum supplied, within $10^{-6}$. Matrix checks use $10^{-9}$ or tighter. Mathematical controls settle strictness and boundary cases. Numerical sampling is not proof or an experimental observation.
