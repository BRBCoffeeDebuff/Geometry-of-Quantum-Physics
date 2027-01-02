# How much does a frequency carry?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Index and replay](README.md) · [Earlier guide](what-the-pulses-can-tell.md)

**One note at twice the frequency. Two notes at the original frequency. Do they always carry the same amount of energy?** Ordinary quantum mechanics says yes for ideal excitations above the same vacuum. Each contributes $\hbar\omega$. Our question is how much of that answer we could reconstruct if we had only interference, clocks and some quantity conserved during our experiments.

A clock tells us how quickly a phase turns. Call the conserved quantity a charge for now. We would need a physical argument to identify it with energy.

## Try to hide the difference

Suppose the low note can carry 1 or 3 units, each half the time. Two independent low notes then give

~~~text
1 + 1      1 + 3      3 + 1      3 + 3
  2          4          4          6
~~~

Give the high note the three values 2, 4 and 6 in those proportions. It can stand in for two lows in a coherent experiment. Compare this with always assigning 2 to the low and 4 to the high.

Even if we test **every circuit** made of gates preserving the sum of angular frequencies and read out the optical labels, the two assignments can look exactly alike. The [construction](hiddenbill.md) works by giving each frequency extra internal states and implementing the gates on those too. It is deliberately more complicated than ordinary optics. It shows which conclusion the optical evidence alone cannot force.

## Close one loophole with a count

Now suppose a separate measurement or physical argument establishes that the high alternative occupies only two distinct charge levels. One of the three totals above has nowhere to go. If a measurement of charge could give away which alternative was used, the relative phase cannot be fully visible to a reader conserving that charge.

In the equal-probability example the best two high levels cover 75% of the distribution. Prepare a plus or minus superposition with equal odds. The usual quantum calculation gives best sign success $(1+\sqrt{0.75})/2$, about 93.30%. For the **80/20** example in the figure it rises to **98.99%**.

![The best two levels leave one total unmatched. The missed sign can be very rare](finiteoctave.png)

With D independent identical low notes, even two possible individual values give at least D+1 distinct totals. A high note with at most D levels can interfere perfectly with those lows only if they carry a fixed amount. [Proof including imperfect readout, finite widths and tails](finiteoctave.md)

If the comparison holds for **every** way of splitting a positive frequency and the charge is nonnegative, a finite count at one frequency is enough. Add the fixed amounts for the pieces and one obtains a single proportionality $E=\kappa\omega$. The argument permits any nonnegative value of $\kappa$. We still owe an explanation of what the quantity is and what sets its scale.

Two other ways to attack the loophole have different costs.

* [Calibrate the octave](octavesign.md). Check how the distribution scales when frequency doubles. This can replace the level count. A bounded test can miss rare enormous payments. We kept the [failed first statistical design](octavesign-redesign.md).
* [Exchange members between runs](octaveswap.md). Two low notes can have the same random payment because of a shared source. Exchanging one with a member of an independent pair can expose that dependence. The operation must include the physical carriers of charge.

## What did the source keep?

A supply can give its own prepared wave to a meter or step down by whatever the meter gained. In the second case the supply can retain a clue about the amount. Taking it away changes what a reader of the meter can learn, even for [identical visible pulses](supplyphase.md).

| What the reader has | What the calculation predicts |
|---|---|
| [Two markers](relativebits.md) raised with probability ¼ using one definite-energy supply, now removed | Each route alone is a coin toss. The reader can tell whether they agree 68.75% of the time. |
| [512 equally populated markers](halftrain.md) made with that common supply and independent fair route choices | The best joint classical readout gives between 246.98 and 256 bits about the routes. |
| [Four fair markers and a known reference](commonclock.md) prepared together | At optimal 75% individual accuracy all four answers are right 49.22% of the time. Independent errors would give 31.64%. |

The half-bit limit has a short geometric explanation. When the total excitation is fixed, turning **every** marker by a quarter-cycle adds only one overall phase. Measuring on either of two perpendicular axes then gives the same distribution. Quantum uncertainty says that the two distributions together must leave at least one bit per marker uncertain. Since they coincide, each leaves at least half a bit. The [matching construction](halftrain.md) recovers almost all of the other half in relative signs.

## Where the end-to-end explanation stands

Shortest distances between [wave histories](what-sliding-loses.md) can organize timing information. Selecting one arm before recombination loses interference. Phase geometry simplifies the half-bit argument and counting simplifies the frequency argument. Both still use the quantum rules for preparations and measurements. None of these experiments identifies a physical shortcut through time.

The most useful next question for **holography** is precise. If a boundary can represent a state and all its rotations generated by the charge, how many independent states must fit on that boundary? Counting visible detector outputs cannot answer this. We must also check whether an unobserved reference could carry the missing states.

All numbers here are derived or simulated. There is no observed departure from quantum mechanics and no derivation yet of a unique irreversible record, the value of an action quantum or the dynamics of matter and spacetime.
