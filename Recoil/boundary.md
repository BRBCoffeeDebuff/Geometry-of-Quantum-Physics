# 28H · What the boundary forgets about three times

[Research plan](../RESEARCH_PLAN.md) · [Previous joint measurement](robust.md) · [Prior work](boundary-protocol.md) · [Proof](boundary-proof.md) · [Data](boundary-data.csv)

Suppose we keep a record of light leaving an apparatus at three different times. On repeated preparations we can read how often each source transferred, and mix two times at a time to find the size and phase of their interference. Could we reconstruct what a device combining all three times would see?

**Even perfect counts and pair fringes can give the wrong answer.** In the [three-source model](train.md), the eight count probabilities and all three complex pair fringes of the selected experiment allow a joint score anywhere between **−.312201 and +.137323**. Both ends are attainable. The proposed state sits at the top. An independent positive-matrix calculation agrees with this range.

![The same counts and pair fringes admit positive and negative joint scores. Near equal early weights, sizable changes in the joint measurement can leave every pair almost unchanged.](boundary.png)

Why? Imagine two labels on a strip of paper, written in order of arrival. A pair device moves the earliest label past the other one to the last time. The order on the strip is now reversed. The joint device in [28G](robust.md) explicitly keeps the order. If the two labels have a component that changes sign under exchange, the devices are measuring different coherences.

For these particular pulses **one extra pair check** fixes the missing information for the score. Look for the sign-changing component when the first two registers are both active. Its probability must be zero for the ideal target. There is also an exact relation between the first two amplitudes that the early pair fringe tests. If that relation holds and the extra component is absent, the two kinds of interference agree in the needed combination. The [proof](boundary-proof.md) gives quantitative error bars when these checks are imperfect.

There is a second failure even with just one possible label. Balance the early histories in a certain way and the information about a phase cancels out of **every** pair. Keeping a coherent third register or recording whether it transferred can give identical two-register density matrices. One of those states is genuinely three-party entangled, the other a mixture separating the third site. The difference is observable only in a joint comparison of the three sites. This example is a constructed family of allowed states. Generating it with the specified oscillator pulses is a separate question.

## What the boundary means here

The surface is the collection of the three outgoing source-column registers. It can be accessed on independently repeated runs. Pair readings require coherent storage of those registers and calibrated mixing of both the source and the column. Counts alone do not supply phase. This is an inverse problem in the spirit of [optical holography](../WaveHistory/hologram.md), where interference reveals information lost in intensities. It does not identify the device with a gravitational boundary theory. Nothing in these data orders unobserved paths by length.

Full two-register density matrices, pair exchange fringes, and a list of observed labels are three different records. For the selected target the pair measurements below recover the mean of the 28G observable. They do not in general recover a full quantum state. For example, any coherence between 000 and a triple transfer disappears in the trace over any one register. The prescribed fixed-number model already removes such coherences. More generally, even perfectly reconstructed outgoing amplitudes do not specify a unique internal route.

## Numbers that can be checked

Write $D_{ij}$ for the probability that exactly one of registers i,j is active, and $z_{ij}$ for half the difference between the sum and difference outputs of a balanced mixer on those alternatives. Both use all runs. The imaginary quadrature is obtained with a quarter-turn. For the target its value is zero. The other register is ignored.

| Registers | Earlier active alone within pair | Later active alone | Real exchange $z_{ij}$ |
|---|---:|---:|---:|
| 1,2 | .178148 | .073223 | .114213 |
| 1,3 | .378605 | .397336 | .092304 |
| 2,3 | .321052 | .444709 | −.029350 |

Choose the ratio $r=1.5597898066223743$ in advance from [the original amplitudes](train-state.csv), in a phase convention with the first two contributions aligned. The gain $\kappa=(r+1)/(r-1)$ is 4.572770. With the checks below passed exactly, the inferred joint score is

$$
\widehat S=-\frac12-\frac38D_{12}+\frac18(D_{13}+D_{23})
+\frac12 z_{12}+\frac{\sqrt3}{2}\kappa(z_{13}-z_{23}).
$$

Substitution gives **+.137323**. A state with the same numbers and different internal labels gives **−.082704** while the formula, used without the extra check, still gives +.137323. The [101 explicit alternatives](boundary-range.csv) span the full range given the eight occupation probabilities. A negative joint score is inconclusive about entanglement. The balanced example in the proof independently establishes an ambiguity of entanglement itself.

## An experimental comparison and a reason to prefer the joint measurement

Make four independent groups of n preparations of the same stationary ensemble. Freeze the ratio, signs and analysis before measuring. Three groups measure the balanced real pair fringes, one for each pair. The fourth tests the orthogonal direction $(1,-r)/\sqrt{1+r^2}$ on the single-transfer part of pair 1,2. In the sector with both active, that fourth setting can also test for antisymmetric labels. In the 2,3 balanced setting make the analogous antisymmetric test when both are active. These tests act in disjoint subspaces. A separate imaginary quadrature scan is a diagnostic. It is unnecessary for the real score in the chosen convention.

Here is a deliberately conservative sufficient rule for ideal instruments. Record every trial. Only claim a positive lower bound by this rule if **no** misalignment or antisymmetry flags occur in either flagged group. Do not delete flagged trials. If flags occur, this particular rule is inconclusive. A general frequency calculation can instead use the [deterministic inequality](boundary-proof.md).

* With no flags, let $b=1-.0025^{1/n}$. Each group's underlying flag probability is bounded above by b except for a one-sided error of .0025. In the fourth group the two flags are disjoint. The bound applies to their sum.
* Allow the reconstruction an error of $E=(\sqrt3/2)(|\kappa-1|\sqrt{(1+r^2)b}+2|\kappa|b)$, taking the relevant probability Q in the proof to be at most one. Estimate the displayed $\widehat S$ by sample means. The three different group scores have ranges of widths $5/8,\sqrt3|\kappa|/2,\sqrt3|\kappa|/2$. For instance pair 1,2 scores $-3/8\pm1/4$ or zero. With R the sum of the three squared widths, reject biseparability only if the empirical estimate exceeds $E+\sqrt{R\log(200)/(2n)}$.
* Two binomial upper bounds and the one-sided Hoeffding bound give family error at most .01 without assuming independence between statistics in the same setting. At the exact target flags never fire. Requiring an additional $\sqrt{R\log(20)/(2n)}$ power margin gives **48,737 per group**, 194,948 independent triples in total. The cutoff is .10608 rounded. This is a design calculation for an ideal instrument, not an information-theoretic lower bound.

With the earlier .92 independent registration and .02 sign error the means of signed readings need separate response calibration. Even after recovering them, allowing .010 unresolved probability bias in a flag defeats this guarantee. The worst-case term from the misalignment flag alone reaches the entire nominal signal at probability .000574 with $Q\le1$. No increase in sampling fixes the stated calibration budget with this rule. If missingness depends on outcomes, missed flags must also be bounded. Verify the phase reference, internal label exchange, registration and the equality of the preparations across settings independently. A spurious early alignment can lead to a false positive.

The [direct joint measurement](robust.md) has the more attractive sample calculation under its own readout assumptions, at the price of a stronger coherent gate. Both follow standard quantum mechanics. The pair reconstruction simplifies an exact calculation. It is less attractive as a detector test under the stated error budget.

## Audit

[Code](boundary.py) traces physical two-register density matrices, implements the mixer and label effects directly and compares with the full joint score. The original state, altered seed, chirp, imbalance, extra phases and mixed inputs are in [the main table](boundary-data.csv). The ratio calibration is frozen at the target in that table, including the balanced failures. The [conditioning scan](boundary-scan.csv) varies the ratio itself. The bound survived [512 mixed-state challenges](boundary-checks.csv). Small negative probabilities of magnitude below $10^{-15}$ in the raw output are roundoff. [Plot code](boundary_plot.py).

An [optional conventional optimization](boundary_sdp.py) separately maximizes and minimizes the score over real positive matrices of dimension 27 with the specified data. Real parts suffice for these real constraints and targets because conjugation preserves positivity. The first complete-pair solver run failed with redundant equality constraints and exact zero probabilities. Projecting out the null spaces of fixed marginals and orthogonalizing the linear equations resolved that failure. Tightening the solver tolerance removed an apparent reversal of coincident upper and lower endpoints by about $3\times10^{-8}$. The resulting estimates agree with both analytic intervals within $10^{-8}$. The inequalities and explicit states establish the endpoints independently.

This calculation gives no new reason for an elementary action scale, a particular recorded label or a physical shortest time. It makes the boundary premise testable by saying precisely which interference and exchange data must be kept.
