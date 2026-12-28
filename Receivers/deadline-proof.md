# 32K · A late question about an earlier plane

[Reader explanation](deadline.md) · [Literature, assumptions and registered design](deadline-protocol.md) · [Numerical checks](deadline.py)

## The causal cut

Retain the [32J signal model](divide-proof.md) and its fair first sign, including the original two-path signal and controlled ancillary input. After the split, delay all three paths until an independent three-way choice can be applied. Use the ordinary direct three-pad test or undo the split, shift the phase of the blue branch by $\theta=0,\pi$, and combine blue and orange on a balanced mixer. Keep the auxiliary exit too. Define $B$ as the direct sole divided probability, $P_\theta$ as the probability of the designated bright detector alone at phase $\theta$, and $D=P_0-P_\pi$. Each rate is unconditional within its randomized arm. No normalization by the number of detections.

The model must have a common pre-switch description of the signal independent of the first sign, and a common pre-query history independent of the later setting. Include shared randomness. A trial can enter either class by the query plane.

* E has already committed to a branch. Allow any direct result but require equality of its two designated event probabilities for the fresh phases. This operational requirement also holds for a quantum state block diagonal in the two branches, with no other access to the new phase and fixed subsequent processing.
* L can respond arbitrarily to either phase. For a direct test a blue success requires a possible blue brightest pad for the original incoming field and first sign, within the [32J tolerances](divide-proof.md#simultaneous-finite-errors). A phase-sensitive pulse that also changes its energy distribution outside this model before direct payment is not in L.

It is sufficient that the phase response averages to zero in E. A hidden branch label by itself does not imply this. These two classes describe a conjectured mechanism, not all causal classical dynamics. In particular a new decision after seeing the last switch need not have either behavior. Ordinary phase signals through shared electronics break the premise as well.

## Exact frontier for these two scores

For a pre-sign field let $C_\sigma$ indicate that the divided branch can win on direct readout under the stated optical tolerances. By [32J](divide-proof.md), at most one sign qualifies. Thus $E C_\sigma\le1/2$. Write $e$ for the overall E fraction. The raw direct indicator is bounded by $C_\sigma+1_E$, allowing exceptions to be accounted for separately. The phase difference is at most $1-e$. Therefore
$$
B\le\min(1,1/2+e),\qquad D\le 1-e,
\qquad |D|\le\min(1,3/2-B).
$$
For the absolute value exchange the phases. For a general direct exception allowance $\beta_B$ and a bound $\beta_D$ on added phase contrast including early leakage, add $\beta_B+\beta_D$ to the sum limit.

This is sharp as a statement about the allowed response probabilities. Align the incoming field with the plus-sign divided branch. For $B\le.5$ use all L, randomly suppress some divided reports on the favorable sign and allow perfect phase classification. For $B>.5$ assign a fraction $2B-1$ of the **unfavorable sign** to E with a guaranteed direct success and zero phase response. Then $e=B-.5$ and $D=1.5-B$. Randomize phase answers to obtain smaller contrast. This is a table of allowed responses. The L phase classifier is given arbitrary power. It need not be implementable by the same passive field alone.

If timing is fixed in advance of the first sign, each L field still faces a fair sign. Then $B\le e+(1-e)/2$ and $2B+D\le2$. The adaptive construction gives $B=1,D=.5$, violating this stricter bound. The [complete enumeration](deadline-vertices.csv) includes 256 deterministic tables with potential divided winners on neither sign or one sign. The direct and phase bit pairs appear in that order, plus sign then minus sign within each pair. Randomization convexifies the tables. Equal phase marginals can use the same random bit for E, since the two incompatible tests are never jointly read. [Linear programs](deadline-data.csv) recover both frontiers at 41 fixed blue rates each within $10^{-7}$.

## Coherence and the boundary memory

For the input photon in A the three amplitudes at the plane are $(\sqrt{p/2},\sqrt{p/2},\sqrt{1-p})$ for $p=5/8$, independent of the first sign. Couple the two blue outputs to memory state $|m_b\rangle$ and the lone output to $|m_o\rangle$. An inverse of the optical divider, then a phase and a balanced mixer, yields a designated-port probability
$$
P_\theta=\tfrac12+\sqrt{p(1-p)}\,\operatorname{Re}(e^{i\theta}\langle m_o|m_b\rangle).
$$
The other output has complementary probability and the recovered unused input is empty. Thus at ideal detection $B=p$ and $D=2\sqrt{p(1-p)}\operatorname{Re}\langle m_o|m_b\rangle$. For a coherent pulse without a copy $D=\sqrt{15}/4$. For an inaccessible perfectly distinguishable copy $D=0$, including when the memory remains unread. A partial copy of real overlap .9 gives .8714 before losses. A complex phase of the overlap can also lower a two-point contrast without destroying coherence. The held-out phase probe in [the memory calculation](deadline-memory.csv) checks this.

Coherently inverting the branch-controlled writing **with access to its memory and any further copies** restores overlap one before recombination. Local trace-preserving operations on the ignored memory alone leave the optical marginal invariant. In an ideal eraser with a controlled inverse, the old mark is removed. Sorting a sample by a later memory result would give a different conditional question. [26N](../Fields/choice-proof.md) already bounds the recoverable information in the presence of an uncontrolled classical copy. The contribution here is to combine the divided-branch test with a fresh relative phase at a defined plane, under an adaptive assignment. The earlier wave-or-particle comparison on [pp. 2–3 of this manuscript](https://arxiv.org/pdf/0710.2597) already uses the common fraction logic.

**A failure of interpretation.** A model may assign an unobservable anticipatory color bit with the desired probabilities before the plane, use it on direct trials, retain both coherent amplitudes and ignore the label on recombination trials. It passes every tested marginal. In a quantum instrument an orthogonal durable copy of the actual branch would have dephased the state. An independent programmed bit does not certify where the energy went. Advance information about the query could do even better, as shown by the leakage control. No observation here would establish a physical future boundary condition.

## Counts and uncertainty

Choose the three late queries equiprobably, independently with replacement. Define a binary test score as follows.

| Late choice | Score one for |
|---|---|
| Direct | 100 or 010 |
| Phase 0 | 100 only |
| Phase $\pi$ | Any pattern except 100 |

The third entry subtracts the same event tested at zero phase. It is not an inference that a quiet gate contained a particle. Equal rates of silence at both phases contribute no difference. The success probability is $(1+B+D)/3$. Under total additive bias .005 in $B+D$ it is at most .835. [Exact binomial tails](deadline-size.csv) at the registered 219,808 threshold among 262,144 iid trials give false rejection probability below $6.5\times10^{-7}$ and miss below .000238 for a success mean at least .841. These bounds condition on independently verified nuisance limits. Keep calibration failure separately within the overall .01 size.

Restore gate readiness before choosing a launch, keep the entire clocked record, and match group delay, bandwidth and phase response before comparing. Audit the order of both coins, time of flight to the cut, random setting independence, feedthrough, differential loss on phase switches, false triggers, detector recovery, input number and gate leakage. For example .001 extra direct bias and .002 on each phase exhaust .005. If calibration is statistical, propagate simultaneous limits from independent blanks, single-arm controls, switch bypasses and optical transfer measurements. For scale, a zero-count upper bound on a rare error at 0.001 failure probability and 8,000 representative independent opportunities is below .000864. This cannot bound arbitrary correlations with the future switch or verify inaccessible histories. Monitor raw times and misses as well as scores. The experiment is local.

[The 32G detector calculation](third-proof.md#statistical-comparison) supplies all eight patterns with .96 collection and detection and independent dark probability .000002 per ready pad. For a one-photon input $B=.599998$ and $D=.929512$, giving mean score .843170. The [simulated counts](deadline-counts.csv) condition on multinomial setting totals and use independent path, loss and dark-pattern probabilities. A 99% simultaneous binomial prediction check covers eleven models, six joint settings and eight patterns. Direct propagation, a six-dimensional unitary with a memory bit, a partial trace and the overlap formula agree within $10^{-9}$. Only the registered one-photon comparison is primary.

The [sensitivity table](deadline-test.csv) retains a 1% same-input two-photon component, a 1% vacuum component and complete vacuum separately. In the 1% vacuum case expected score .838072 is below the registered cutoff .8385. The one simulated rejection is a fluctuation. Never claim power from that draw. The unrestricted table control and the hidden-label control concern the response assumptions, not a new source prediction.
