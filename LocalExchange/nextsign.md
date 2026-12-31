# 65H · Each pulse can supply the phase for its successor

[Index](README.md) · [Prior work and test design](nextsign-protocol.md) · [Program](nextsign.py) · [Data](nextsign-data.csv) · [Paths](nextsign-paths.csv) · [Search](nextsign-search.csv) · [Trials](nextsign-trials.csv) · [Replay](README.md#replay)

Remove the phase standard. Start a two-level memory on the lower level. Is each pulse in phase or out of phase with its predecessor?

One pair can be compared with 75% success. A third pulse changes the problem. The middle pulse must help read the first and then help read the last. If each answer and deposit must be settled on time, the best mean accuracy on these **two** comparisons is **72.00%**. Storing all three until the end would allow 75% on both.

![The middle exchange helps one comparison and can hurt the next. The repeated design keeps a nonzero contrast even without an initial phase reference.](nextsign.png)

There is a more basic difference from [65G](clockreuse.md). Against the original clock the average advantage must fade away. Against the preceding pulse **at least 69.24% accuracy can be maintained indefinitely** in the ideal model. Each new pulse carries the phase to be used for the next question. The source must maintain the common relation between its successive preparations.

## Precisely what changes

As in [65E](tworeceipts.md), the two band modes have equal shape and an energy separation of one in calibrated units. Each pulse is $(L+S_i H)/\sqrt2$ with the $S_i$ independent uniform signs. A common unknown phase of the upper components is allowed throughout. The receiver has no external phase reference. Its reusable energy levels are 0 and 1 with arbitrary finite degeneracy. Begin with any stationary memory. It can retain classical reports and use them to control later steps. Each arrival is absorbed into a separate two-band meter, with the remaining energy in the memory. No access to an earlier meter's coherence or to the true signs. Allow no energy-carrying memory elsewhere. Let
$$
 V_i=\mathbb E[S_{i-1} S_i Y_i],\qquad i\ge2,
$$
where $Y_i=\pm1$ must be fixed on the arrival of pulse $i$. The accuracy on that pair is $(1+V_i)/2$. We optimize the average over pairs. A test of getting both answers right is a different objective.

## A sharp three-pulse bound

After any complete step, averaging over all signs so far leaves a level-diagonal memory, including histories. Indeed, averaging over the current sign gives a mixture of the two incident bands. For each incoming level and band, different outgoing levels require different receipts and become orthogonal. As in 65G, the settled meter also carries the fractional spectral offset.

Condition instead on only the most recent sign. The two possible memory states are $\rho_+$ and $\rho_-=Z\rho_+Z$ where $Z$ is $+1$ on level 0 and $-1$ on level 1. The diagonal blocks are unchanged and the off-diagonal block $X$ reverses sign. To see this, start the step from the sign-averaged previous state. Within a fixed incoming level and a fixed receipt, the outgoing level changes by precisely one between the two incident colors. A relative minus sign therefore acts as $Z$ up to a common phase. This also shows why retaining a classical history of earlier reports gives no additional source of phase.

For the next comparison the sign-sensitive block is $X$ between the two possible levels. As in [65G](clockreuse.md) the only interfering columns are low with level 1 and high with level 0. The contrast is at most $\|X\|_1\le1/2$. In particular this bounds any single pair.

### Two answers must share one middle interaction

Decompose the state conditioned on $S_1=+1$ into pure components and use their $Z$ images for the negative sign. In one normalized component write $p$ for the level 1 weight and $1-p$ for the level 0 weight. With pulse 2 let $\sin\alpha$ be the norm for low input from level 1 giving a high deposit and $\sin\beta$ the norm for high input from level 0 giving a low deposit. These refer to the normalized vectors of that component at the two levels. Take both angles in $[0,\pi/2]$, choosing any value for an absent vector.

As in 65G the current contrast is bounded by the overlap in the two receipt bands. But to carry the phase of pulse 2 onward we must now **write a new phase**. Averaging over $S_1$ removes the old off-diagonal block. From initial level 1, the high input has only the high receipt. The low input can accompany it there only with amplitude norm $\sin\alpha$. The analogous amplitude from level 0 is $\sin\beta$. The two input amplitudes supply a factor $1/2$. Taking trace norms after setting aside the meter therefore gives the following bounds per component,
$$
 |V_2|\le\sqrt{p(1-p)}\sin(\alpha+\beta),\qquad
 |V_3|\le\|X_{\rm new}\|_1
 \le\tfrac12[p\sin\alpha+(1-p)\sin\beta].
$$
These bounds allow arbitrary pointer and degenerate memory directions. Combine components by linearity for the current score and by the trace-norm triangle inequality for the next one.

Set $\theta=(\alpha+\beta)/2$, $z=2p-1$, $w=\sqrt{1-z^2}\cos\theta$. The weighted sine sum equals
$\sin\theta\cos((\alpha-\beta)/2)+z\cos\theta\sin((\alpha-\beta)/2)$.
By Cauchy–Schwarz it is at most $\sqrt{1-w^2}$. Also $\sin\theta\le\sqrt{1-w^2}$. Thus for each component and hence in the mean,
$$
 |V_2|+|V_3|\le\max_{0\le w\le1}(w+1/2)\sqrt{1-w^2}
 =.88008629652\ldots .
$$
The maximum is at $w=4/(\sqrt{33}+1)$. The same argument applies to every overlapping triple in a longer train. The maximum per pair is .44004315 for three pulses and this gives an asymptotic upper bound by grouping disjoint pairs of comparisons.

## An explicit instrument

Within a slot let $j$ be the input band and $k$ the previous level. If $j=k$, the receipt is $j$ and the level stays put. Otherwise keep those values with amplitude $\cos\theta_i$ and exchange them with amplitude $\sin\theta_i$. For **both** terms use the symmetric pointer vector for $k=0$ and the antisymmetric one for $k=1$. This assigns the pointer phase by the **previous level**. The two middle columns are orthogonal, as required, and the two alternatives for any fixed previous level share a pointer. Each nonzero amplitude conserves the energy sum.

Starting from the lower level, the first angle $\pi/2$ places the whole first sign in the memory and settles the low receipt. The outgoing sign-sensitive block at step $i$ is $\sin\theta_i/2$, since either starting level yields the same amplitude for the new coherence. The previous two-level weights add to one. Consequently
$$
 V_i=\tfrac12\sin\theta_{i-1}\sin(2\theta_i).
$$
The three angles $\pi/2,\arccos w,\pi/4$ attain the bound. A repeated angle with $\sin^2\theta=2/3$ yields $V=2/(3\sqrt3)$ on every comparison if also used to initialize. This optimizes the constant-angle rule. We have not proved it is the optimum over all long adaptive schedules.

**Delayed comparison.** If all pulses can be stored, measure in the tensor product sign basis after dephasing only between different total high-band numbers. Equivalently, average that product measurement over a common phase. Given a common phase mismatch $\phi$, each correct-sign correlation is $\cos\phi$ and the adjacent product has mean $\cos^2\phi$. Averaging gives .5 simultaneously on every pair. In an energy-conserving realization each total sector may leave the appropriate number of high receipts at the end with degenerate report directions, retaining the matched offset for each pulse. It requires coherent access to unsettled pulses. It fails the immediate timing condition.

## Measurements and limitations

Run **python3 -B nextsign.py**, seed 65008. The program propagates the measured branches for a triple and separately merges histories by the latest input sign for a long train. It checks all allowed energy shifts and column norms. The collective calculation projects onto each total and evaluates the full product sign measurement. Direct numerical search with unequal exchange angles reproduces the two- and three-pulse maxima within $10^{-12}$. For four and six pulses it finds attainable averages .42183 and .40705. Neither is certified optimal. At fixed angles through 256 arrivals the propagation agrees with the product formula to $10^{-9}$.

| Device | Mean contrast | Simulated mean |
|---|---:|---:|
| Planned triple | .440043 | .44113 |
| Immediate maximum for the first pair | .426777 | .42759 |
| Read memory energy every time | 0 | .00171 |
| Quarter turn on the middle pulse | 0 | .00493 |
| Store all three | .500000 | .50353 |

Prepare 100,000 independent triples and average the two signed scores within each triple. Keep every launch, logging energy, timestamp and answer. A late or missing answer scores zero under the immediate test. Include any disturbance of subsequent slots in the independent bias budget. Verify energy isolation, absence of fresh phase signals, randomization, pulse coherence, common phase drift, reset between triples, blanks and multiple outputs. Reject above .470043149 allowing .006 adverse bias. The block score has range length two. The sampling bound is $e^{-28.8}$ plus calibration risk. If delayed answers are secretly counted as immediate, the collective mean gives a miss probability below $e^{-28.69}$. An honest timestamp reveals that bypass directly.

The ordinary quantum amplitude calculation already gives all these predictions. Squared amplitudes of the same coherent branch network reproduce the intensity weights. Geometry identifies the two angles used to read and write a comparison. It supplies no explanation of an individual irreversible mark or a universal energy spacing. The long-train gap is between .38490 attained and .44004 allowed for mean contrast. Can access to past receipts narrow it?
