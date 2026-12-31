# 67J · One switch, two ways to fund a mark

[Index](README.md) · [Prior work and test design](paidchoice-protocol.md) · [Program](paidchoice.py) · [Data](paidchoice-data.csv) · [Optics](paidchoice-optics.csv) · [Controls](paidchoice-control.csv) · [Trials](paidchoice-trials.csv) · [Histogram](paidchoice-hist.csv) · [Replay](README.md#replay)

**A dark lamp may simply have failed to respond.** We can stop asking it to tell us how little light arrived. Instead, count energy that actually did work. The new comparison uses one switch, two possible ways of combining a pair of waves and a record of which lamps spent a full unit.

Our noisy photon calculation gives a score of **.90125** against an upper bound of **.87268** for a class of divisible waves. The difference is conditional on a strict energy budget and independent choices. It vanishes in our example at 95% absorption. This is a proposed test of one model for what the waves carry. It gives no evidence that conventional quantum mechanics fails.

![Prediction against a two-projection bound as the choice probability varies. Loss, phase noise and larger stores reduce the margin.](paidchoice.png)

## How to read one block

Two arms reach a late switch. Physically route the entire pair to one of two separate receiver banks. Every lamp starts a block with at most half a unit available and can keep at most that much for the next gate. All stores are separate. No energy enters an idle lamp. One spent unit is removed from the available funds by the gate boundary.

* With probability **one third**, send the arms directly to A and B. On the first sole mark add ½. On subsequent sole marks add 1 if the same lamp as the previous sole mark reports, otherwise ½. A silence or double gives zero, and the remembered name stays unchanged.
* With probability **two thirds**, send the arms through a balanced mixer to the sum and difference lamps. Add 1 for a paid sum-port mark, even in a coincidence. Do not change the remembered direct name.
* After 192 independent choices subtract ½ for the sum lamp's possible starting fill. Divide by 192. Keep all outcomes, timestamps, quiet gates and routing choices. The difference lamp is recorded for checks.

For example A, bright, blank, A, B, bright gives $1/2+1+0+1+1/2+1-1/2=3.5$ before normalization. The two A marks need more funding than alternating A and B. This remains true even when the lamps know the switch history.

## Why any admitted wave has a ceiling

Let $a,b$ be the two incoming classical fields, including unresolved modes, in units where squared norm is actual transferable energy. The known linear transformation must apply to all admitted modes. Allow arbitrary shapes, random instructions, variable energies and dependence on every past result. The current switch must be independent of this information **after the fields have been committed**. Assume the mean total energy $T=\|a\|^2+\|b\|^2$ averaged over all launches is at most one. This is an independently calibrated upper bound in units of a paid mark. There is no upper bound on each pulse.

There are two steps.

1. **Record cost.** On direct gates supply to each lamp the larger of the two actual inputs $u=\max(\|a\|^2,\|b\|^2)$. This change can only help. The direct score is exactly the [minimum common supply](equalfeed.md) on one arm, so it cannot exceed the sum of $u$ on the direct gates. The mixed gates can be skipped in this ledger because they add no income to either direct lamp. At the sum port, the total number of full payments minus its initial capacity is at most the sum of its incoming energies $v=\|a+b\|^2/2$ on mixed gates. Arbitrarily many missed reports or losses are allowed. No dark response curve, scaling with intensity or upper saturation threshold is required.
2. **Geometry.** Conditional on the incoming pair, with direct probability $p$, the expected available credit is $p u+(1-p)v$. Choose the larger arm as the first coordinate. On each mode the corresponding quadratic form has matrix
$$
 H_p=\begin{pmatrix}
 (1+p)/2 &(1-p)/2\\
 (1-p)/2 &(1-p)/2
 \end{pmatrix}.
$$
Its trace is one and its determinant is $p(1-p)/2$. Interchanging the two arms preserves the eigenvalues. Hence
$$
 p u+(1-p)v\le \lambda(p)T,\qquad
 \lambda(p)=\frac{1+\sqrt{p^2+(1-p)^2}}{2}.
$$

Only a two-dimensional rotation is involved. Concentrating all the energy in one path makes $u$ large. Keeping both waves equal and aligned makes $v$ large. The top eigenvector is the best compromise. This part is [established projector geometry](paidchoice-protocol.md). It is tight for the incoming wave, without any guarantee all that energy can be used to make individual marks.

Sum and average to obtain $\mathbb E S\le\lambda(p)$ for the block score $S$. At $p=1/3$ this is $(3+\sqrt5)/6$. The record can fluctuate above it on a single block. At $p=0$ or 1 there is no competition between settings and the optical bound returns to one. The proof uses the larger incoming arm on each gate to cover a **whole history**. A single shot with one mark and half-unit stores would only earn half on a direct gate. The gain in sensitivity comes from the repeat bill.

## Ordinary prediction

Prepare independent narrowband inputs with one occupied incident mode and the other in vacuum. Use probabilities .001, .998, .001 of zero, one and two photons in a gate. The mean energy is one payment in the monochromatic approximation. An ideal input photon produces the balanced in-phase superposition. Direct probabilities before absorption are $(.5,.5)$ and mixer probabilities $((1+V)/2,(1-V)/2)$ with $V=.996$. Coherence loss acts independently on each photon. Let each photon be absorbed with probability $e=.99$. Each active channel has independent false probability $d=.00001$, with recovery between gates. Merge hits into one reported bit per lamp. A real report needs at least one paid absorption. A false bit is charged to the error budget.

With number generating function $G$, the unconditional probabilities per launch of a direct sole mark and of a bright flag respectively are
$$
 q=2p[(1-d)G(1-e/2)-(1-d)^2G(1-e)],\qquad
 r=(1-p)[1-(1-d)G(1-e(1+V)/2)] .
$$
Each expression follows by counting silences, including the probability of two direct flags. The sole names are independent fair labels. By the [repeat count](equalfeed.md),
$$
 \mathbb E S=\frac{3q}4-\frac{1-(1-q)^n}{4n}+r-\frac{1}{2n}.
$$
At $n=192$, $q=.329507$, $r=.658029$. This calculation uses an incident excitation and an absorption law. It does not assign a spendable fraction of the incident photon to both direct lamps on every run.

| One change from the primary comparison | Predicted score |
|---|---:|
| None | .90125 |
| Ideal photon, phase, absorption and no false events | .91276 |
| 95% absorption | .86472 |
| 95% contrast | .88610 |
| Zero contrast | .57306 |
| One full unit of capacity at each lamp, scored accordingly | .86844 |

At larger capacity use [67H's fill recursion](equalfeed.md) in place of the half-unit repeat shortcut and subtract the corresponding initial bright allowance. The .95 contrast case leaves very little room for error at the chosen cutoff. The .95 absorption and larger-store examples lose the separation entirely.

## Verification, calibration and failure conditions

The [optical check](paidchoice-optics.csv) compares the formula, independent matrix diagonalization, finite angle grids and unresolved complex waves. The top eigenvalue and its propagated field agree to $10^{-9}$. [Explicit enumeration](paidchoice-data.csv) over occupations, independent routes, losses and false flags matches the generating formulas within $10^{-10}$. An independent two-store recursion gives the same expected direct bill. The [simulation](paidchoice-trials.csv) gave **.901195** with standard error .000054 on 80,000 independent blocks, seed 67010. Codes 0–3 are direct and 4–7 mixed with two flag bits, first lamp weight 2. The [histogram](paidchoice-hist.csv) includes the initial subtraction in half units.

The registered threshold is above .885, with a total adverse score shift no greater than .004. The score lies in an interval of width one because at most one point is earned per gate. By Hoeffding the false rejection bound is $\exp[-160000(.885-.004-.872678)^2]<1.6\,10^{-5}$ and the miss bound is $\exp[-160000(.901253-.004-.885)^2]<3.8\,10^{-11}$. Within-block dependence is permitted by the null. These risk bounds need independent blocks or the corresponding conditional bounds, and a valid calibration. They do not cover a post hoc change of the optical settings.

**What to calibrate.** Verify a lower energy removed per credited event, an upper bound on the total energy available at the entrance to the switch and capacities in those same units. Include all side modes, prior excitation, feedback, switch work, reset and any return from a recorded mark. Measure both switch transformations independently. Use a clocked source, fixed gates covering the pulse and response, full recovery, and include ambiguous or misplaced signals in the error allowance. One false direct label can increase the minimum bill by at most one unit, since an extra unit at that time suffices to fund it. A false bright bit costs at most one as well. Missing actual payments only relaxes the budget.

If the calibrated mean energy divided by the minimum payment is $s$, and capacities in those payment units still satisfy the premises, replace the ceiling by $s\lambda(p)$. A 1% increase in this ratio costs .00873 in score, more than the proposed bias allowance. If the entire .004 were used for this error it would allow an increase of only .458%. The score would reach the predicted mean at $s=1.03274$ even without any other errors. Changing the unit of all energies together leaves the test unchanged.

**[Counterexamples](paidchoice-control.csv).** A source that knows which route will be used can send a whole unit to the chosen direct lamp or align both arms for the mixer. Its mean score was .91285. Permitting unpaid flags gives .91258. Ten-unit stores misreported as half a unit give .91282. An adaptive source choosing the optical eigenvector on the basis of earlier marks but respecting the switch and storage assumptions gave .76519. This last example is not an optimization certificate.

**Decision.** Keep the mean-energy inequality. It asks less about how a detector responds to weak light than [the calibrated dark-meter test](refillcap.md). It requires independently bounded source energy, genuine payments and an isolated finite store. This local apparatus is no Bell test. The result explains how a geometric wave model can fail and gives no derivation of the photon or its unit of action. Next quantify how to choose the switch probability when storage is less tightly bounded.
