# 29C · When the meter can see phase

[Research plan](../RESEARCH_PLAN.md) · [Prior work](coherent-protocol.md) · [Sharp bounds and examples](coherent-proof.md) · [Numerical check](coherent.py)

We found a fault in a tempting shortcut. A small clock checks the meter's answer by turning one branch forward, then using the answer to turn it back. On a phase-randomized source the fraction of wrong labels is twice the alarm rate. On a coherent source that rule can give **133% wrong**.

The clock changes what the meter sees. The two branches can interfere differently for different reports. A large alarm rate may reflect this interference even if the meter performs well on inputs with a known clock level.

## What one reading tells us

Use two experiments on independent preparations. In the first, retain the coherence, choose the probe angle uniformly over a full turn, and record the alarm probability p. In the second, measure the clock level first, then let the same meter report its label. Call the proportion of disagreements in the second experiment D. This is a measurable comparison of two procedures. There is no assumption of an unseen level in the first procedure.

![The exact possible combinations of coherent alarm probability and sequential error. Three labels allow a region of possibilities. For two levels, allowing a third report opens a region around the earlier exact relation.](coherent.png)

With d possible clock levels, $d\ge3$, and reports confined to those d labels, we can say exactly

$$
\frac{4p}{d}\ \le\ D\ \le\ 4p(1-p).
$$

Every value in that interval is possible when these are the only restrictions. For **three levels and p = 25%**, the sequential error can be anything from **33⅓% to 75%**. Two different [constructed meters](coherent-data.csv) reach the endpoints on the same equally weighted coherent input. Their phase-randomized alarm rates immediately separate them, at 16⅔% and 37½%.

For two levels and exactly two possible labels the old identity $D=2p$ still holds under the full-turn probe. Permit a third report and it fails. A saturation flag or another output is a physical change to this test. The [full theorem](coherent-proof.md) includes extra labels, degenerate levels and hidden states. With no upper limit on the number of levels, a 1% alarm rate still guarantees $D\le3.96\%$ under the model. No strictly positive lower bound then follows from that alarm rate.

## The geometric reason

Think of the measurement as placing the wave in separate output slots. One vector represents the whole wave. A second vector keeps just the parts sent to the slot with their own clock label. The squared length of the second vector is the probability of agreement in the sequential experiment. The coherent experiment measures its projection onto the first vector.

One projection bounds the length. It cannot in general tell us the length. Centering the individual contributions around their average gives a second bound, which is useful when an extra output slot is allowed. The [proof](coherent-proof.md) constructs devices that attain both limits. This geometric picture replaces an optimization over infinitely many measurement implementations by two scalar inequalities.

## How to challenge this result

* **Coherent sign change.** Reflect the equally weighted three-level state through the plane perpendicular to itself before measuring in the original basis. The full-turn alarm probability is 2/3. The sequential error is 8/9. Rotating the prepared state by a third turn with respect to that same detector changes the alarm to 1/3 while leaving the sequential error at 8/9. A global phase of the entire vector cancels. A relative shift of the phase origin between source and detector need not.
* **Too short a wait.** With occupied levels 0 and 1 and an extra report 2, let the effect for 0 project onto $(|0\rangle+i|1\rangle)/\sqrt2$. The effect for 2 is its complement. Use the real equal superposition. The full-turn alarm is .375, and the half-turn reading is .534155. For a coherent state both sine and cosine terms matter.
* **Angle leakage.** A meter told the angle can pick an incorrect shift of 1 through 256 that comes within $2\pi/256$ of a full turn modulo $2\pi$. This follows by partitioning a circle into 256 arcs for the 257 successive multiples including zero. It can make every report wrong while the conditional alarm stays below .000151. The trusted operation and isolation assumptions cannot be removed.
* A classical model that first samples a clock level and then draws a fixed label conditional on that level gives $D=2p$. Ordinary coherent quantum evolution predicts the whole region. Coherent classical wave simulations of the same linear operations can exhibit interference too. No universal test for quantumness follows.

## Prospective measurement and decision

Use a three-level coherent preparation, calibrated controlled rotation, meter with exactly those three permitted labels, and the [feedback sequence](clock.md) with the external angle uniform over a full turn. Three equally likely angles $0,2\pi/3,4\pi/3$ suffice on consecutive levels 0, 1 and 2. The device must be unable to learn the angle except through the interaction with the prepared system. Calibrate the controlled phases and the absence of extra levels independently. Treat missing or invalid records as uncertainty with their worst possible scores. If the hardware legitimately has a fourth output, use the extra-label analysis.

For one predeclared setting, test $D\le.01$ against $D\ge.10$ allowing an absolute experimental bias .005 in p. The largest observed alarm probability under the null is .0125. The smallest under the alternative is $(1-\sqrt{.9})/2-.005=.02065835\ldots$. Reject at **68 or more alarms in 4,000 independent launches**. Exact binomial tails give size .008502 or less and power above .957. The three-input-level case with extra reports takes 8,700 with a threshold of 158 in the [cost table](coherent-cost.csv). With seven levels, or six with extra reports, the allowed biases already overlap at these targets. The zero trial count in the table denotes an infeasible separation for this test. These are alternative designs, with no multiple testing on one dataset.

For measuring assignment quality alone, **prefer deliberate phase randomization**. The [simpler comparison](clock.md) takes 290 trials under the same bias and hypotheses. Keep the coherent version to learn whether interference affects the response. A low disagreement bound concerns these prepared states and the tested labels. Whether the receiver physically gained the reported energy is still open.

## Checks and limits

[Explicit effects](coherent.py) realize the boundary formulas in 126 cases. Direct controlled rotations, two phase grids and independently dephased trials agree to $1.5\times10^{-15}$. The test includes 360 random complex preparations and meters with degeneracies. At fixed uniform input the [independent optimizer](coherent_sdp.py) constrains only positivity, completeness and sequential success. Complex effects can be averaged with their conjugates at this real input, leaving both objectives fixed. The two solvers reproduced 112 endpoint values within $4\times10^{-9}$ of the formulas.

This result is conditional quantum measurement theory. It simplifies a comparison of measurement orders. It supplies neither the phase generator nor the probability postulate. The next useful question is how much of the assumed displacement law can be obtained from loop readings on one reference state.
