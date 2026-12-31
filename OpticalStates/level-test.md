# 38N · Testing the one-state prediction with return bits alone

[Example](level.md) · [Full-calibration bound](level-proof.md) · [Frozen comparison](level-protocol.md) · [Scores](level-scores.csv) · [Sample size](level-test.csv)

## What to measure

Pair two independent vacuum releases. Score one if the two return bits match, including two blanks. For a third release displace the same incoming mode by a randomly selected real amount and score one if the detector returns to its ready state. Subtract the average third score from the average pair score. This measures how many states the pointer needs **under a translation assumption**. It cannot identify the energy or action stored. Test before any conditional reset.

For the [one-mode endpoint](meter-proof.md) use independently verified vacuum variance one and real label $u$ of norm one. Take $m\sim N(0,1)$ independent of the apparatus and apply coherent label $q=mu/2$, so $X$ has conditional mean $m$ and variance one. Forgetting the shift gives $N(0,2)$. Average added occupation is $1/4$. Use a smooth finite-energy mode with known phase reference, incident waveform $D_+q$ in the normalized convention, allowing preparation time. Verify both marginal histograms independently on a reference receiver. Uncontrolled phase or bandwidth mismatch can spoil them. This is a test of a driven probe on the vacuum and a displaced mixture. The signals are not counts of incoming photons.

## Why it works without a complete response curve

Keep the pure ready state, fixed translation and projective return of [the proof](level-proof.md). Now allow **any** survival function $b(x)$. Write $B$ and $B_2$ for the blank probabilities on the two ensembles. For independent standard normal $X,Y$,
$$
\operatorname{Tr}\rho^2=\mathbb E|\langle\psi_X,\psi_Y\rangle|^2
=\mathbb E b(X-Y)=B_2.
$$
Only the first equality uses the pure-state ensemble. The second uses translation, and the last uses the distribution of differences. The independent pair match rate is $B^2+(1-B)^2$.

Let $L$ be the unconditional probability outside the ready ray and a designated $d$-dimensional signal space $E$. In the squared Hilbert–Schmidt norm of $\rho$ retain only the two diagonal blocks on the ready ray and $E$. Cauchy–Schwarz on the latter gives
$$
B_2\ge B^2+(1-B-L)^2/d,\qquad
L\ge \max(0,1-B-\sqrt{d(B_2-B^2)}).
$$
An observed $B_2<B^2$ beyond uncertainty challenges the model assumptions themselves. For $d=1$ and $L=0$ the score $W=B^2+(1-B)^2-B_2$ must be nonpositive. Coherence between the blocks can make it negative.

Under Gaussian calibration $B=1/\sqrt2$, $B_2=1/\sqrt3$ and
$$
D= W=2-\sqrt2-1/\sqrt3=0.0084361684\ldots
$$
so $L\ge0.0147741$ to rounding for one signal state. Using the full response raises the lower bound to $0.0967408$. The two-width result alone is silent for $d\ge2$ at these rates. At half gain even $d=1$ is inconclusive. A two-state linear rotation with $b(x)=\cos^2(x/\sqrt2)$ has score zero. A nonlinear two-state rotation and a classical coin with the same Gaussian blank law as the reference both give $D$, since their pairwise state overlaps need not implement differences. This test distinguishes restricted instruments within ordinary physics.

## A fixed decision with known error budget

Use fresh preparations, new independent displacements and a randomized schedule. The primary comparison uses $n$ disjoint vacuum pairs and $n$ independent broadened releases. With one indicator per pair and one per broadened release, Hoeffding's one-sided bound on deviations of their difference by $t$ is $\exp(-nt^2)$. The $2n$ independent terms have range lengths $1/n$. No assumption of binomial errors on simulated grid points is involved.

* Require independent calibration bounding adverse shifts of the **score** by 0.0015 under either model. One possible allocation is 0.00025 bit error per release (union bound 0.00075), 0.00030 for the sum of the three input distribution errors in total variation, and 0.00045 for remaining calibrated drift and model errors. These are design requirements. No precision has been demonstrated. Verify pure preparation, the return projector, the same generator and the absence of hidden conditional operations separately.
* Fix $n=\lceil\log(100)/(D/2-0.0015)^2\rceil=623333$, or 1,869,999 launches. Above 0.00421808422 reject confinement to one signal state under the stated hypotheses. Below it challenge the calibrated Gaussian reference. Use the exact $D/2$ in analysis. Equality gives no decision. Each directional risk is at most 0.01 under its respective model conditional on the calibration bounds. If those bounds themselves carry statistical risk, add that risk or redesign the allocation.
* Keep all launches, including missed bits. Bound each affected indicator by both extremes and require the entire resulting score interval to be on the relevant side. Monitor recovery time and correlations. If independence fails, this sample-size guarantee fails. Do not reuse pairs, fit the broad rate, select a width after inspection or pool auxiliary checks as independent confirmations. Other widths, gains and level projections are diagnostics.

For a direct storage test an independently calibrated, commuting action meter can count signal and off-level flags on all launches. It requires a verified rank and the action resolution to distinguish nearby values. A positive bit score by itself says nothing about a level with uncounted degeneracy. Neither experiment compares two rival fundamental theories.
