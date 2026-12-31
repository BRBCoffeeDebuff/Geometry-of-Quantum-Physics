# Can the geometry of light explain how much a detector receives?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Proof for two paths](sameblank-proof.md) · [Proof for three](thirdpath-proof.md) · [Reproduce all nine studies](README.md#replay)

**We can recover equal steps and the usual probabilities from a particular rule connecting two experiments. The missing explanation is why a real detector should obey that rule.** These are mathematical results and simulations. The predictions coincide with ordinary quantum optics in the setting studied here.

## Start with the time history of the light

Record the two versions of a pulse on the same clock. Take the accumulated difference in their waveforms as a boundary height. Imagine filling in the surface above that boundary with the smallest possible integral of squared slope. Under [specified frequency and normalization conditions](../ActionScale/boundary-proof.md), the minimum measures a squared distance in units of action. This is a useful form of boundary reconstruction. The extra coordinate measures how strongly the fine detail is damped. We have no evidence that a photon travels down that coordinate or finds a shorter physical route through time.

The shortest calculation for the next step uses **two arrows**. Give one a length of .7 and the other .3. These are contributions to the returning wave after a 70/30 splitter and its inverse. Turn one around. The sum now has length .4. Its square is .16, so .84 of the wave goes away from the original port. A direct splitter can send that same .84 to a test port. In a coherent interferometer both paths matter, even if one alone would have required the least adjustment.

## The one comparison that does most of the work

First measure how often the test port is empty when it receives wave fraction $d$. Call this frequency $G(d)$ for a fixed positive total. Then use the reversing interferometer. Compare a direct empty port with **all the action returning** to where it started. The test is whether the same $G(d)$ describes both.

For the second part, take the readings of the individual arms on separate runs before recombination. Give each amount $X_i$ a clock speed $h(X_i)$ shared by all ports. Larger amounts turn faster. Zero does not turn. Turn each clock according to the local phase setting, add the angles on the same trial, then average the resulting unit arrows over trials. The crucial assumption equates the squared length of this average with the chance of full return.

$$
 \boxed{\displaystyle
 \left|E\exp\left(i\sum_i \phi_i h(X_i)\right)\right|^2
 =G\left(1-\left|\sum_i p_i e^{i\phi_i}\right|^2\right)}
$$

Here $p_i$ are calibrated fractions of a classical wave. The expression inside $G$ comes from wave geometry. The left side is a construction from a **joint distribution of readings**. No joint measurement of the arms and their subsequent undisturbed interference is assumed. The equation is a physical hypothesis about distinct trials. Geometric reconstruction of the boundary supplies no proof of it.

## Why two paths and then three?

1. At two paths, turning through a complete cycle gives perfect return. This constrains differences of clock speeds to integers. The fastest variation in the phase scan comes from comparing two records, everything in one arm and everything in the other. Their frequencies are measured directly by the blank tests. [Matching these numbers across splitter settings](sameblank.md) forces $G(d)=(1-d)^n$ for some integer $n$ and the familiar binomial probabilities for the labels. One arm phase is varied and the other is held at zero.
2. A three-unit example still admits amounts $0,.6,2.4,3$ for labels 0 through 3. In two paths the nontrivial pair .6 and 2.4 adds up correctly.
3. [One three-way splitter](thirdpath.md) with all three arms active and independent phase controls forces every partition of the labels to occur. In particular $(1,1,1)$ must be allowed. Three times .6 gives only 1.8. The unequal assignment fails conservation. In general combining one label with any pile must add the same amount. This is how equal spacing follows without specifying the average split.

At the 70/30 setting above an input of two units has full return probability $.16^2=.0256$. Directly reading the two arms would instead give 9%, 42% and 49% for zero, one or two units in the first. A continuous classical wave has returning intensity fraction .16. It has no intrinsic probability of a full two-unit return.

![A joint test that distinguishes laws with identical single-port data](thirdpath.png)

We altered the probabilities of joint outcomes while preserving every separate port histogram. At equal splitting with phases 0°, 120° and 240° the proposed clock calculation on the altered table gives one third. The return from the wave geometry and ordinary number optics is zero. This [prospective comparison](thirdpath-check.md) is a test of consistency. No apparatus producing that altered table has been demonstrated.

## Compare the cost of the explanations

| Question | Conventional calculation | Geometric reconstruction |
|---|---|---|
| What goes in? | One occupied mode in a pure number state, with the other inputs empty | A fixed measured total in one input, blanks elsewhere, individually conserved nonnegative readings |
| What is calibrated? | Passive mode rotation, phase shifts, a common action unit and ideal number readout | The same wave fractions and phases, identical blank events and a shared strictly increasing response. Its shape starts unknown |
| What predicts the readings? | Expand the $n$th power of the rotated creation operator, then apply the Born rule | Require the boxed phase law for the binary scan and a joint scan. Use the highest oscillation, factorization and conservation |
| What do we gain? | Short predictions, including general input states with the rest of the theory | See why this particular phase rule would constrain both the unit and its allocation |
| What is missing? | The calculation starts with the number ladder | The rule connecting the histogram to a coherent return, and the physical origin of its calibration |

For $m$ active ports the return wave uses $m-1$ independent fractions and $m-1$ relative phases. Both descriptions use these controls. One must also check that common phase shifts leave the proposed histogram response unchanged. The unknown function $h$ can be more demanding to calibrate than a single constant. A common step $a=h^{-1}(1)$ follows on the tested levels. Rescaling all amounts and changing the argument of $h$ preserves every dimensionless prediction. This does not fix a numerical value of $\hbar$.

**Assessment.** The reverse argument explains a connection between the amount and the destination. The conventional forward calculation is shorter. No extra predictive reach over quantum mechanics has been demonstrated. The proof gives a law of frequencies. It does not pick an outcome on a given run, create an irreversible record, explain many populated inputs, or construct a theory of matter and gravity.

## What we tried and why it matters

| Notes | Finding |
|---|---|
| [44A](commonrate.md), [44B](localangle.md), [44C](arcmean.md), [44D](halfturns.md) | Binary response geometry gives conditional predictions from other settings. Singular changes or a violation of triangle consistency can evade calibration. Binary rates alone give no unit. |
| [44E](divider.md), [44F](changing.md) | Matching two action scales in an angular sweep also forces a unit and binomial division if the entire total distribution is conserved. Keeping only its mean admits fractional counterexamples. |
| [44G](equalreturn.md) | Equal wave displacement and a linear phase rule suffice under regularity. A moving offset and an early zero reveal two distinct failure modes. |
| [44H](sameblank.md), [44I](thirdpath.md) | Identical empty events remove regularity. Joint phase calibration removes the need for a prior linear conversion or stipulated average split. A response with plateaus can hide genuinely different amounts. |

The [next assignment](../RESEARCH_PLAN.md) is to derive or break the boxed relation using a reversible meter. The first check is whether a mechanical phase interaction predicts a **probability** or merely a measurable mean wave. Counting either as the other would put the desired answer into the readout.
