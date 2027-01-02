# 71O · Count the failed transfers

[Index](README.md) · [Prior work and test design](twoledgers-protocol.md) · [Program](twoledgers.py) · [Data](twoledgers-data.csv) · [Controls](twoledgers-controls.csv) · [Trials](twoledgers-trials.csv) · [Risks](twoledgers-risk.csv) · [Replay](README.md#replay)

**A switch can pick its opportunities.** Give each of two signals a randomly chosen scale, 1 or 1.3. A device that works only when the scales agree can make every accepted transfer look perfect. For independent fair choices that opportunity occurs only half the time. For two signals sharing the same random scale it occurs every time.

The strongest reading here is how often the switch works **including all failures**. If it works almost always and no other system supplies the difference, most launches have similar scales. We can drop linear mixing. We still have to assume that a scale relates physical energy to the generator of time evolution separately for each field.

![Success fractions for a selective switch and a bound on how often a mismatched transfer can occur](twoledgers.png)

## Subtract the two balances

Consider two parts of a closed system. Let $K_i$ be additive contributions to their free time generator, in angular frequency units. Use separately calibrated energies $E_i=A_iK_i$ with baselines subtracted, where $A_i>0$ has units of action. During one operation the factors stay fixed, but may vary from run to run. For quantum transitions use commuting input labels and commuting output labels. An initial joint eigenstate or a mixture is sufficient. A two-time measurement defines a different protocol if the input has coherences. Hidden scales may be classical labels or conserved sectors of a commuting spectral decomposition. [70W](onecenter.md) alone does not guarantee that representation for a physical apparatus.

Write $\Delta K=\Delta K_1+\Delta K_2$ and likewise for energy. For every transition,

$$
(A_1-A_2)\Delta K_1=\Delta E-A_2\Delta K .
$$

Strict conservation of both totals forces equal scales **whenever the first generator changes**. For fixed unequal scales the two totals separately determine both generator values. The same result follows without a transition measurement for a unitary strongly commuting with the totals in each sector, by joint spectral calculus. Degenerate states can still mix. This is the [established joint selection rule](twoledgers-protocol.md).

No oscillator ladder or rotation was needed for the subtraction. In particular it applies even to ordinary classical trajectories assigned these two conserved quantities. For instance, rotate two complex amplitudes through an angle depending on their total squared length. Let $K_i$ be a fixed frequency times the squared amplitude in dimensionless coordinates. At common A the two balances hold. The transfer varies continuously with angle and intensity. This rescaling example assumes the two classical charges and infers no quantization.

## Imperfect balance

Let S be a successful receipt requiring $|\Delta K_1|\ge g>0$. Suppose the full launch ensemble has a certified budget

$$
\|\Delta E\|_{\mathrm{RMS}}+\|A_2\Delta K\|_{\mathrm{RMS}}\le b.
$$

An independently known upper bound on $A_2$ times the generator RMS error can replace the second term. Without such information the budget can itself require the unknown scale. Here b has energy units. For $d>0$,

$$
\Pr(S,\ |A_1-A_2|\ge d)\le\min\{1,b^2/(g^2d^2)\},
\qquad
\Pr(|A_1-A_2|<d)\ge\Pr(S)-b^2/(g^2d^2).
$$

The first event forces the squared difference on the right side of the balance identity to be at least $g^2d^2$. Integrate and use the RMS triangle inequality. The second result follows by splitting S. The constant is sharp. With fixed gap .15, unit transfer on 1% of trials, no other change and exact total K conservation, the RMS defect is .015.

### Does this force one value?

* With independent scales and exact balance, success probability $p$ is at most the probability of equality, the sum of products of common atom masses. For $p>1/2$ both distributions have a **common atom of mass at least p in each**. Indeed the largest mass a in the first distribution must be at least p. Let h be the mass at that point in the second. Then $p\le ah+(1-a)(1-h)$. Since $a>1/2$, necessarily $h>1/2$, and the right side is at most h. Perfect transfer thus forces a common constant under independence.
* With independent scales and $\Pr(|A_1-A_2|<d)\ge1-\epsilon>0$, averaging over the second scale gives a point y around which the first has mass at least $1-\epsilon$ within d. The second then has mass at least $1-\epsilon/(1-\epsilon)$ within $2d$ of y. Otherwise independence would give more than $\epsilon$ probability of mismatch. The bound becomes uninformative for large errors.
* Without independence, even perfect transfer allows an arbitrary shared random value. No result sets its numerical value. Independence of the **two scales within a launch** is different from independence of launches for statistics.

## Broken controls and checks

The [program](twoledgers.py) uses levels 0, 1, 2 in each input, in units of one angular rate. It finds simultaneous energy and generator eigenspaces from the diagonal matrices and exponentiates a coupling only inside the selected sector. When allowed, a single excitation moves with probability .96. Two excitations in the first port stay there with certainty. A fixed linear beam splitter with the single-excitation probability .96 would instead leave both there with probability $.04^2$. The state evolution is unitary and linear, while the input-output relation for field amplitudes is nonlinear.

[Matrix checks](twoledgers-data.csv) pass $10^{-10}$. The predicted success probability is .96 for fixed equal or shared random scales, .48 for independent fair choices and .3648 for independent first-value probabilities .8 and .3. [Sampled trials](twoledgers-trials.csv), seed 71015, check 2,000 and 30,000 launches per variant. This is a constructed selective device. Conservation permits its blocking behavior but does not demand high throughput even on a match.

[Controls](twoledgers-controls.csv) identify the assumptions that matter.

* Conserve K alone. A swap with unequal scales costs .3. Reverse the ordering on half the trials and the mean cost vanishes while the RMS cost remains .3.
* Conserve energy alone. With scales 2 and 1, one generator unit in the first port can become two in the other. Total K changes by one.
* Supply two additional modes of scales 1 and 1.3. Transfer one unit from the low to the high scale in the signals and simultaneously from high to low in the auxiliary pair. Both global balances hold exactly. The signal budget must include the auxiliary changes.
* If the factors themselves can change, the subtraction omits terms $K_i^{\rm out}\Delta A_i$. Swapping both the generator values and their scale labels conserves both totals automatically.

## What a test would require

Use calibrated incoming packets with generator values $(1,0)$ in reference units. Count receipt at $(0,1)$ and score every other record, including a miss, as failure. Determine energies by an independent energy standard, and determine generator labels by an independent phase or occupation calibration. Monitor control work, any borrowed reference, and all loss channels. An ordinary number-conserving converter with one fixed action scale predicts no scale obstruction. No measured laboratory budget is available.

The [registered test](twoledgers-protocol.md) assumes $g=1$, $d=.15$, $b=.015$. If at least .2 of launches have that much mismatch, success is at most $.8+.01=.81$. With .01 probability bias the recorded null rate is at most .82. Reject above .90 on 2,000 independent launches. The .96 target gives at least .95 after bias. The [one-sided Hoeffding limits](twoledgers-risk.csv) are $7.63\times10^{-12}$ for a false rejection and $4.54\times10^{-5}$ for missing the target. The two sample sizes and broken controls are diagnostics. A positive result rules out only that mismatch fraction under the two-charge budget.

**Decision.** The most useful simplification is to count transfers without modeling the switching trajectory. The physical price is two independently justified balances and the per-field energy law. In conventional quantum mechanics the time generator already equals energy divided by a universal constant. Treating the two as separately measured here leaves their relation to be established. This is the largest remaining premise in this argument.
