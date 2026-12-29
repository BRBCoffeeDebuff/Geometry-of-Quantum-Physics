# 34F · One downward step can hide in a perfect spring

[Research record](README.md) · [Comparison fixed first](ladder-protocol.md) · [Proof and checks](ladder-proof.md)

Imagine two sources. Measure the energy of each at rest, turn up the force, let each settle, and repeat. Both give the same parabola at every force. Remove the force suddenly and measure the mean energy. Again they agree exactly. Give both the same free time to run and the force phase advances at exactly the same rate.

**Would they give the same fraction of zero readings?** At force one the first source gives about 37 zeros in a hundred trials. The second gives about 30. The remaining energy readings compensate. The mean on both instruments is exactly one.

![In the second ladder the chain of connected states runs through free levels 0, 1, 2, 1, 2, 3 and so on. The chance of zero differs despite identical mean energy.](ladder.png)

A dot is an internal state. A line is a coupling that the force can drive in both directions. Read left to right to build the lowest state, without imagining a particle taking this path in time. In the familiar source you climb one step with each link. In the other you can reach a **different** state at energy one after passing energy two. The downward step uses the conjugate phase. Two of the phase turns cancel, but their strengths still multiply. This changes the mixture of energy levels at fixed average.

## What this decides

* **One state per level.** Within the [specified class of sources](ladder-proof.md), exact quadratic response even on a small disk forces every link strength of the ordinary oscillator. No measurement of the driven excitation gap is needed. Measuring finitely many derivatives only constrains the beginning of the ladder.
* **Allow repeated levels.** Exact response plus the same clock fails. The second source is fully connected, with a unique lowest state for every force, and has the same energy even after an arbitrary sudden switch in the sense of its **mean excess**. Its excitation gap when driven can fall below one. The [gap condition](force.md) was doing real work.
* **Geometry.** Compare forces 0.500 and 0.501. For the second source the chance of being excited after the switch is about $1.1583\times10^{-6}$, above the proposed $10^{-6}$ ceiling. For a quarter turn at 0.5 the phase around the loop through the vacuum is 0.260272 radians versus 0.25 for the oscillator. A static energy curve misses this phase.

## An instrument and a stopping rule

Prepare each ground state independently, release the drive rapidly and read zero versus positive **free** energy. A zero reading requires calibrated level readout. A missing report stays unresolved. Use separate spectroscopy to count levels and resolve links, measure the force strength, sweep speed and temperature independently, and verify vacuum and excited readout errors on known states. Relaxation before readout increases the apparent vacuum fraction. Repeat with shorter release times to bound this bias. A classical spring recovers the equilibrium and mean excess curves. It has no built-in random vacuum report.

The [primary setting](ladder-test.csv) was fixed at 0.5. The ordinary and repeated-level sources predict 0.778801 and 0.775118. Their difference is only 0.003683. With total absolute probability bias at most 0.00092064, 2,716,650 independent trials suffice by Hoeffding for a one-sided error under .01 per specified law. Reject the ordinary prediction if even the upper possible zero fraction is below 0.77695950. Reject the alternative if even the lower fraction is above that value. Use the unrounded midpoint in the table for the decision. A bias bound this tight may well fail in practice.

The stronger setting at one was exploratory. A **fresh** experiment fixed there gives a 0.070184 difference, threshold 0.332787 and 7,480 trials for a bias budget of 0.01754 by the same calculation. Choose one comparison before taking data. An unplanned scan cannot inherit the error rate. These are simulations and designs for distinguishing two quantum sources. Both obey standard quantum theory.

## What got simpler?

The ordinary oscillator already predicts its zeros by completing a square. The second source also admits a sum of squares, with one conjugated link. This makes a sharp distinction visible. Knowing the cost of the best state for each drive does not tell us how the best states fit together. A minimum in the geometry of a field history faces the same logical issue when promoted to a state preparation rule. The extra internal states are not additional physical directions for light.

**Next.** Look for a constraint on what the drive can actually excite. Measuring every level, including ones the force cannot reach, may be unnecessary.
