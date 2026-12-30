# Does one flash mean all the light arrived there?

[Plan](../RESEARCH_PLAN.md) · [One pulse from beginning to end](../ONE_PULSE.md) · [Previous guide](what-three-lamps-test.md) · [Evidence and replay](#evidence-and-replay)

**A single flash can follow one percent of the action.** There is a geometric condition under which the reporting lamp must receive everything. The condition depends on how the detector works. We still lack a theory that derives the detector, the action unit and the individual event from the geometry of light.

## Start with a trick

Send a small piece of size one and a large piece of size 99 independently to three equally likely sites. Light a lamp whenever the local sum is one or 100. It always follows the small piece. On two launches out of three the large piece goes elsewhere. Make the lamp respond to 99 or 100 instead. Its address has exactly the same statistics. The mean amount there changes from **34% to 99⅓%**. [Which piece is detectable?](chosenpiece.md)

What if the meter has no access to a perfect number? Draw a pointer that turns as it receives action. Use a fresh random choice of three sites among four on every launch. The lamps have no information about their partners other than a memory they could have prepared together in advance.

Imagine the spare lamp replacing the one that lit. It must light. If it replaces a dark lamp instead, it must stay dark. Two inputs that leave nearly identical states cannot let it do both. This is the entire idea behind the [replacement proof](litshare.md). It also explains why keeping all the missed and multiple reports matters.

## Can a single surface explain light and detection?

[Draw a light pulse](../ActionScale/boundary.md) by following its integrated electric field over time. Use this trace as the edge of a surface. Fill the inside with the smallest possible sum of squared slopes. In the stated wave model the minimum computes the action. The surface is determined by its edge. This is the useful geometric meaning of a boundary description here. Its depth measures smoothing. We have found no evidence for light travelling in an extra time dimension.

Now trace how the state of a meter turns with increasing action. Try the same rule. The switch from field history to meter response is a physical hypothesis.

| Rule for the detector | What follows for one perfect report |
|---|---|
| Just price the surface of a smooth response | [Both whole and split deliveries approach zero cost.](pinmeter.md) A surface can overlook a narrow change at one setting. |
| Price two squared turns divided by the gaps in input amount | [The lowest possible cost forces a whole deposit.](twosteps.md) This uses a different functional and requires known amounts. |
| Use the original surface and require each equal increment to apply the same rotation, with a full amount taking half a cycle | [The minimum forces whole delivery and predicts a real interference curve.](equalsteps.md) The rotation law and calibration are new assumptions. |

The last rule can be tested. Apply two smaller increments in succession and compare the complete response to one application of their sum. A single final lamp reading can miss a change in the phase. Interfere the two implementations against the same reference.

![One response curve with two possible answers, despite minimum harmonic cost](equalsteps.png)

Here is where the explanation stops. The cheapest meter in the last row can use three components. Half its weight stays still and one quarter turns each way. After half a cycle the moving components have reversed sign and the entire state is distinguishable from the starting state. On a **half-sized dose**, two lamps with precisely this same wave can report with probabilities **25% and 75%**. One requires the full-input direction. The other accepts any direction perpendicular to the empty-input direction. The additional direction matters. A conventional quantum calculation just projects the same vector onto two different spaces. Geometry makes the ambiguity easy to draw and leaves the physical choice of space open.

## Which question is experimentally accessible?

1. **Was there one excitation at the source?** In ordinary quantum optics, hiding which three of nine meters are active gives a [bound on the one-photon fraction](blindtriple.md) under controlled passive splitting and phase randomization. [A missed polarization](hiddenmodes.md) can conceal another photon. [A larger test](manymeters.md) tolerates more missed light. These comparisons already assume a quantum optical field.
2. **If a fixed classical amount was divided, where did it go?** [A bounded local pointer](shortmark.md) or [a calibrated spare](litshare.md) can answer under different assumptions. If sensitivity is twice the minimum, even a lamp receiving nothing can be the only one that lights.
3. **Does the same meter really operate in all settings?** [Interfere each pair of inputs on the spare](sparefringe.md). Perfect reporting requires that the three measured contrasts sum to at most one. A hidden label during operation can defeat a separate calibration. These three numbers do not give an amount in joule seconds.
4. **What is the simplest way to separate the two minimum-cost readers?** Independently supply a half input 100 times. The two examples predict about 25 and 75 reports. With the decision line at 50 and the stated preparation assumptions, either ideal error probability is at most 0.000004. [Assumptions and allowances](equalsteps-check.md). This would distinguish the two engineered readers, both consistent with quantum theory.

These are separate preparations. The first starts with a quantum field. The second starts with three definite classical amounts. Using the first as proof of the second would assume the missing connection. No laboratory data were collected.

## End-to-end assessment

| Question | Current answer |
|---|---|
| How do the available histories interfere? | A time boundary gives a useful wave distance. [Keeping only a winning route](../TemporalPaths/minimum.md) loses the phase carried by alternatives. |
| Does one economy principle select an amount? | A common harmonic cost can select whole delivery in a calibrated family of meters. Minimization and reliable reporting are imposed. No universal value of the total follows. |
| Does this determine which outcome occurs? | A specified readout yields probabilities. Two allowed readouts disagree on a new input. The geometry has not selected the readout or produced a permanent individual event. |
| Is the full account simpler or more predictive than quantum mechanics? | The spare argument is a useful shortcut. The complete model uses quantum state space and probabilities, plus an assignment, a classical division, a control law and a cost. No verified new prediction about fundamental physics follows. |

The next question is whether a detector can use a definite local amount while still letting the paths interfere if the meter is reversed. Begin by comparing one coherently split excitation with a random classical delivery having the same local counts. Include whatever storage could carry the phase. Count the cost of restoring it.

## Evidence and replay

The [cumulative record](README.md) links each note to its source commit, literature search, comparison, proof, checks, data and figure. The series starts at commit 758d533339ee51a1dfa3f5a80561e54ff545f232. Run the [isolated verifier](verify_spare.py) from the repository root in the [pinned environment](README.md#replay).

~~~sh
python3 -B OpticalStates/verify_spare.py
~~~

It reruns Notes 55A through 55J in a disposable directory and compares every output byte for byte. Statistical errors in the proposed experiments are separate from numerical tolerances.
