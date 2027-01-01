# Can one turn explain the size of a signal?

[End-to-end plan](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us) · [One pulse](../ONE_PULSE.md) · [Index and replay](README.md)

A meter on the left turns a pointer clockwise. A meter on the right turns it the other way. The amount each meter receives determines how far it turns the pointer. An equal split cancels the turn. Delivering too much to one meter can bring the pointer right back to the start.

**There is a best turn for getting the pointer away from its starting direction per unit of action.** It is about 134 degrees. If a source gets the best possible average displacement for its measured budget, every nonempty launch must get this right. It must send a single amount entirely to one meter. A mix of worse turns cannot achieve the best ratio.

![The best slope touches the displacement curve once at positive action. The average location on the right also records the destination bias.](onecontrast.png)

[Read the two-line inequality and its assumptions](onecontrast.md). The displacement here is the loss of the pointer's forward component. It is half the squared length of the chord. The optimum angle comes from a [known cosine bound](https://doi.org/10.1103/PhysRevA.81.062133).

## Try it on 100 launches

Picture 25 blanks and 75 identical active pulses. Over many repetitions, 70% of the active pulses go left. The other 30% go right. For the best turn the difference output of a reference interferometer lights on average **63.34 times per 100 launches**. Now replace ten of every hundred launches that delivered to one side by equal splits. Keep the energy budget fixed. The predicted average drops to **54.90**. This is a reference reading. It does not say two photon counters fired.

An independent calibration must show that the turn measures the same action as the energy meters. At a fixed angular frequency $\omega$ the action here is energy divided by $\omega$. With the [error budget in 74B](onecontrast.md), 8,192 reference trials suffice to test this particular change. Tiny splits can remain invisible within the error. If both amounts can be read accurately every time, read them directly.

## Try to break the explanation

Suppose nature uses the least action compatible with the measured average pointer position. We can test that claim by taking the very same saved pulses and changing the sensitivity of the pointer.

![The phase circle divides into a triangle and three outer regions. As sensitivity changes, the least compatible mean touches the actual mean at one setting.](phasemin.png)

For our unchanged source the average cost is 0.75 units. At the best angle the least compatible cost is exactly 0.75. At 1.8 radians a different source can give exactly the same pair of pointer readings for **0.70567** units on average. Its active pulses are bigger but rarer. Which source would the minimum principle pick?

[The proof for every pointer reading](phasemin.md) shows this conflict is unavoidable whenever there are blanks and both destinations occur. The same source can be optimal at only one positive sensitivity. A source using only one side can behave differently. This is why the assumptions matter.

## What one reading leaves open

* **Direction.** At the optimum the sideways component tells us the imbalance. Near it, swapping the two meters in a carefully chosen source gives the same average pointer yet changes the first mean from .43517 to .31483. [Turning off the second tag](onetag.md) narrows the interval to .00226 in this example before sampling error.
* **Memory.** [Reversing the order of two operations](ordertrace.md) detects some ways a divider can affect the next. A shared sign can escape. [Reversing the entire preparation](echoangle.md) can reveal a stored turn, but cannot tell if a later divider uses it. [A forward comparison](signedpath.md) can test its effect on the final meter. The single pointer test skips these internal stages by assuming direct access to the final actions.
* **Scale.** The optimum is an angle. To convert it to an action we divide by an independently known number of radians per unit action. We have yet to explain why different materials and frequencies should share a scale, or why natural sources would always reach this optimum.

## What if we turn the dial twice as far?

Keep two measurements, but change the second one. First measure how far the pointer falls short in its forward direction. Repeat with twice the sensitivity. Here are the simulated rates in the reference difference output.

| Preparation | Ordinary | Double | Least mean | Actual mean |
|---|---:|---:|---:|---:|
| 25% blank and 75% whole units | 46.020% | 71.128% | .75 | .75 |
| 25% blank, 65% whole units and 10% split equally | 39.884% | 61.645% | .65 | .75 |
| 35% blank and 65% whole units | 39.884% | 61.645% | .65 | .65 |

In every row the ratio of the second rate to the first is 1.546 to three decimals. For one active size, doubling the angle makes the ratio $2(1+\cos v)$. Solving gives a turn of 1.8 radians. The rate at that turn then gives the active fraction.

**How do we know we were allowed to assume one size?** We can check. The [joint lower bound](doubleturn.md) is valid even when pulses have many sizes or split between meters. An independent mean that reaches the bound forces the one-size interpretation and rules out splitting. Only the first and last rows reach it. There is no need to tune the sensitivity to a special angle.

![The turn can be recovered from a ratio. The recovered size of a pulse stays fixed up to a half-turn and can then decrease even for an unchanged source.](doubleturn.png)

An instructive failure comes from replacing some blanks in the last row by rare large pulses. Give each large pulse exactly enough action to rotate the pointer once around. We can make the resulting mean agree with the middle row. The two preparations then match at **every integer multiple** of the sensitivity, even though only one preparation ever splits. At a mean above the minimum, additional readings of that kind cannot always tell us why.

## Does this simplify quantum mechanics?

For testing the amount in this apparatus, one finite phase measurement and a mean replace a chain of tests with small changes and assumptions about what happens between them. That is a simplification. For predicting the data from a prepared 70/30 source, conventional wave interference with random deposits or a quantum mixture gives the same weighted sum of three phase points. Minimizing adds a premise that fails when applied separately at every sensitivity.

The earlier [geometry of wave histories](../TemporalPaths/minimum.md) keeps alternatives coherent until recombination. The shortest turn here lives on a circle of measured phases. Neither result establishes that light traverses an extra time direction. A [boundary description](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) would still have to specify which physical quantity generates the phase and what makes a lasting individual record. We have no evidence for a departure from quantum mechanics.

The next question is what changes with color. We want to separate a genuinely shared action scale from a meter whose sensitivity changes with optical frequency.
