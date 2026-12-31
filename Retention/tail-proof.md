# 31V · From one balanced pulse to the worst possible late pulse

[Read the example](tail.md) · [Precedents and protocol](tail-protocol.md) · [Reproduction index](README.md)

## 1. Which post-measurement statement?

Take a calibrated orthogonal one-photon basis, one early mode H and $d\ge2$ later slots. The source prepares

$$
\sqrt p\,|1\rangle_E|0\rangle_L
+\sqrt{1-p}\,|0\rangle_E|\psi\rangle_L ,
$$

with unit late state $\psi$. Use quantum instruments, a fixed initial apparatus independent of the input, and Born probabilities. The [timing argument](silent-proof.md) alone does not imply these premises.

Suppose first that the early instrument touches E alone and neither its result nor any physical remnant can influence L or the later analyzer. Let $A$ be its quiet effect with vacuum and one-photon diagonal entries $a,b$. The unnormalized quiet late state is obtained by tracing E after applying the effect. In the basis $(|0\rangle,|\psi\rangle)$ its diagonal is $(pb,(1-p)a)$ and its upper off-diagonal is $\sqrt{p(1-p)}\langle0|A|1\rangle$. Positivity of both $A$ and $I-A$ bounds that element of $A$ by $\sqrt{\min(ab,(1-a)(1-b))}$ in modulus. The late one-photon block is exactly $(1-p)a|\psi\rangle\langle\psi|$. It survives unchanged up to weight. For $a=1,b=1-\eta$ the quiet state is a mixture with vacuum. At $p=.5,\eta=.9$ the matched port occurs on half of **all** launches but only $10/11$ of quiet launches. An early click can be missed without leaving a photon in the future. The limiting cases $p=0,1$ and a detector blind to everything give the corresponding direct probabilities. Conditioning on an event of zero probability is undefined.

When the apparatus can act on L through a delay or retained memory, no such factorization follows. The [control states](tail-controls.csv) include an orthogonal time label, a partial label with real overlap .6, and a deterministic sign inversion. The first two direct late readings always give .25 each at $p=.5$. A balanced analyzer gives joint quiet and matched probability $(1+\mathrm{Re}\,c)/4$, where $c$ is the overlap of the two environment vectors. Relative signs are included in those vectors. Random independent phase erasure gives the same output channel as orthogonal recording in this example.

## 2. Exact slot preservation

Use a single fixed dilation $V$ of the entire apparatus up to a trusted late analyzer. Include flags for every early result, missing excitation and loss. Keep only the output subspace of no early report and a returned late photon, carrying an arbitrary environment. Count every other record as failure for these tests. Let the returned slot register be the intended dimension $d$. Unknown internal degrees of freedom go in the environment. Assume perfect success with the correct slot on each late-only basis input $|j\rangle$.

Then $V|j\rangle=|j\rangle|v_j\rangle$ in the successful subspace with $\|v_j\|=1$. This follows immediately by projecting a unit vector onto a subspace with probability one. It allows arbitrary nonorthogonal tags and deterministic phases. The channel multiplies each late density matrix entry by the corresponding overlap. Direct timing then agrees for **all** late inputs. No mixture of phase rotations needs to exist.

For any pure input with an outside reference write $|\Psi\rangle=\sum_j |j\rangle|a_j\rangle$ with $w_j=\|a_j\|^2$ summing to one. The matched joint projection onto $\Psi$ after the device leaves environment vector $\sum_j w_j v_j$. This gives the squared return for an arbitrary entangled input. For mixed inputs the same calculation applies to a purification. Every probability vector is feasible without a reference. In particular the equal late superposition tests $G=\|\sum_j v_j/d\|^2$.

**Sharp guarantee.** If the equal-input return is at least $G$, then for every input the matched probability is at least

$$
L_d(G)=\left[\max\left(0,1-\frac d2(1-\sqrt G)\right)\right]^2.
$$

This recovers [Haah et al., Eq. (96)](https://arxiv.org/pdf/2302.14066#page=36) for phase errors. Their argument uses eigenvalues on a circle. Here we need the vector version for a potentially mixed output.

**Proof.** Regard complex environment vectors as real vectors with scalar product $\mathrm{Re}\langle\cdot,\cdot\rangle$. Let $u=\sum_j w_j v_j$ be the nearest point of their convex hull to zero, length $r$. If $r=1$ the claim follows immediately. Otherwise the directional derivative toward every vertex gives $u\cdot v_j\ge r^2$. Equality holds at every vertex with positive weight, since their weighted average is $r^2$. Thus the displacements $v_j-u$ on this support all have the same positive length $\sqrt{1-r^2}$ and their weighted sum is zero. No weight can exceed half, by the triangle inequality against the remaining displacements. It follows that

$$
d\sqrt G\le\left\|\sum_j v_j\right\|
=\left\|2u+\sum_j(1-2w_j)v_j\right\|
\le 2r+d-2.
$$

This proves the bound even if the nearest point lies on a high-dimensional face. The only geometric fact needed is the equal length of the supported displacements.

**Attainment and failure cases.** For $r=\max(0,1-d(1-\sqrt G)/2)$ choose scalar tags $e^{\pm i\arccos r}$ for two slots and one for all others. Their equal pair has return $r^2$. Their flat return is $((d-2+2r)/d)^2\ge G$ with equality whenever the guarantee is positive. This proves sharpness for a certified lower limit G, including zero. For $d=8$, $.99$ gives $.9603015094$. Beyond $d\ge 2/(1-\sqrt G)$ even complete failure of one pair can remain compatible. With $G=1$ all tags agree. A single coherent probe with every coefficient nonzero then suffices in addition to exact slot calibration by equality in the triangle inequality. Without a coherent probe, one changed sign is invisible. A probe with a missing slot has the same problem on that slot.

**Why the calibration matters.** A unitary that interchanges two slots leaves the flat input fixed and takes an individual slot to an orthogonal one. Even replacing G by the process entanglement fidelity does not permit this vector bound on arbitrary channels. Map slot 1 to slot 2 with an orthogonal environment flag, leaving every other input slot untouched with a common flag. The maximally entangled return is $((d-1)/d)^2$ and the worst return is zero, below the putative $1/4$. The individual diagonal vectors no longer have unit length.

## 3. Imperfect slots and interference from the earlier wave

Let $\epsilon$ bound the mean failure probability, counting missing returns, incorrect slots and early flags on uniformly selected late-only slots. For each $j$ let $b_j$ be the probability of correct return with quiet early flag. Project $V|j\rangle$ onto that subspace and normalize, obtaining $W|j\rangle=|j\rangle|v_j\rangle$. Use any unit tag in a vanishing projection. The outputs have mutually orthogonal slot labels, hence $W$ is an isometry on late inputs. The comparison is uniform even after tensoring with an idle reference,

$$
\|V_L-W\|_{\mathrm{op}}^2\le\|V_L-W\|_{\mathrm{HS}}^2
=2\sum_j(1-\sqrt{b_j})\le 2d\epsilon=\delta^2.
$$

For any input and its matched projection, failure amplitudes are norms of projections onto the orthogonal complement. Their difference is at most $\delta$. Thus a lower bound $t$ on either return gives a lower bound $B(t)=\max(0,1-(\sqrt{1-t}+\delta)^2)$ on the other. Apply it first to the flat test and again to the worst-case guarantee. Every late-only return is at least $R=B(L_d(B(G)))$. This is sufficient, with no optimality assertion for imperfect data.

An early-only test next bounds by $e$ the probability of silence **and any successful one-photon output in the late subspace**. In a superposition the two contributions to a matched output can add destructively. By the reverse triangle inequality their joint probability of no early report and the specified late return is at least

$$
J=\left(\max\{0,\sqrt{(1-p)R}-\sqrt{pe}\}\right)^2 .
$$

Use the same bound for a retained reference. The projection of the normalized early contribution into the desired late mode and reference cannot exceed its entire late norm. For $d=8$, $p=.5$, $G\ge.99$, $\epsilon=e=10^{-5}$ one gets $R\ge .9438946$ and $J\ge .4688800$. At $\epsilon=e=.001$ the guaranteed joint rate falls to .31183. The [sensitivity table](tail-robust.csv) varies dimension and both tolerances. No normalization by the quiet subset has been used.

## Independent calculations

* [Opposed phases](tail-data.csv) for six dimensions and five angles agree with direct matched projections and simplex optimization within $10^{-9}$. Dimension 5 and 17 were held out.
* [Random complex tags](tail-tags.csv) use 216 arrays in two to eight environment dimensions. The code applies the isometry directly to random states entangled with a three-state reference. Independent constrained minimization varies all slot weights. For a feasible vector $w$ and real Gram matrix $M$, the convex tangent plane bounds the residual optimality gap by $2(w^TMw-\min_j(Mw)_j)$. The maximum was $2.48\times10^{-7}$, below $10^{-6}$. Direct projection identities agree within $1.5\times10^{-15}$.
* [Imperfect devices](tail-leak.csv) use 108 joint isometries from polar decompositions of perturbed matrices, with coherent mixing between the early and late inputs and an outside reference. The code calculates the actual projection before comparing it to the conservative formula. This family tests the linear estimate, with no claim that every randomly generated isometry is a causal optical design. [Comparison controls](tail-controls.csv) use explicit amplitudes for quiet vacuum, early reports and the late modes. Completely dephasing the late labels has the same direct probabilities as not marking them.
* [Reproduction](README.md) runs [tail.py](tail.py) and [tail_plot.py](tail_plot.py). Seed 3122000 for tags, deterministic offset +100 for the separate leakage tests, 3122001–2 for counts. All propagation is discrete finite matrix algebra. No integral or time stepping is needed.

## Counting test

Use an independent launch trigger, a trusted single-photon source, d calibrated orthogonal late modes, an early flag, and an independently characterized interferometer realizing the inverse preparation before the late count. The same instrument and reset are required for all cells. Randomize the settings. The input labels must not leak to the tested instrument. Calibrate the phase reference, time gates, readout modes, extra photons, dark counts, efficiency and pulse weights separately. Count missing and outside-mode returns as failures. Count and retain coincidences, early flags and all late times. Test the unconditional early record against changes of the later analyzer. A violation calls for investigating leakage or an invalid causal description. Ordinary field amplitudes give the opposed-phase example for power. Transferring this claim to count probabilities and arbitrary references assumes the quantum model.

One four-cell comparison with $N=1,048,576$ independent launches per cell.

1. Send individual late slots uniformly at random and permit at most one incorrect or missing return in total.
2. Send only H and permit at most one late success without an early flag.
3. Send only the equal eight-slot superposition and require a joint quiet and matched rate at least .996.
4. Only if those tests qualify, compare the state $\sqrt{.5}|H\rangle+.5(|1\rangle+|2\rangle)$ with its intended matched late output $(|1\rangle+|2\rangle)/\sqrt2$. Reject the common implementation if the all-launch joint rate falls below .40.

For the first two rates allow at most $2\times10^{-6}$ absolute calibration error each. If an underlying error exceeds $10^{-5}$ then the probability of passing that cell is at most the binomial CDF at one with parameter $8\times10^{-6}$. For the other two rates allow .001 absolute systematic error and .003 sampling. The simultaneous bound on a false rejection is

$$
2\Pr\{\mathrm{Bin}(N,8\times10^{-6})\le1\}+4e^{-2N(.003)^2}<.004271.
$$

Outside these bad events the flat rate exceeds .99 and the predicted joint rate is at least .46888. The switched control preserves the first three settings perfectly and dephases the tested pair only in the last. At zero observed rare calibration errors in the population, the chance of missing this switch is at most $2e^{-2N(.003)^2}$ by the two adverse common-rate tails, since the target drops to .25. This is a deliberately inconsistent control, achievable if the settings leak.

**Feasibility failure.** Even when both measured rare error rates are just $10^{-6}$, the probability of passing both rare tests is .51537. At $2\times10^{-6}$ it is .14466 ([design](tail-design.csv)). Thus the stipulated .05 miss bound is specific to the nominal zero rare rates. It does not hold across the calibration budget. A [lossy control](tail-test.csv) at just .0001 loss fails to qualify. The ideal and switched simulated joint rates were .50011 and .25039. The smaller sample is exploratory, with 99% simultaneous binomial ranges across 24 counts. A failure to qualify yields no decision. The error budget is too strict for an uncalibrated lossy implementation.

**Decision.** Retain the sharp perfect-slot result and the explicit failure of timing-only inference. One useful next step is to include measured loss as part of the map to separate it from possible coherent damage. Keep reporting raw probabilities and test whether unequal transmissions can be separated from changes of phase.
