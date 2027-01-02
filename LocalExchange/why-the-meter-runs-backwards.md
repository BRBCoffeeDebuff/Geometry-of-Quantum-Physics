# Why does the meter run backwards?

[One pulse](../ONE_PULSE.md) · [Previous guide](what-keeps-the-wheel-turning.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine a wave passing from a central resonator to two side branches. A dial on each branch keeps track of the action exchanged on the outward pass. Then we run the wave controls in reverse with the dials disengaged. The next outward pass starts wherever the wave actually ended up.

**Prediction challenge.** Launch once from the center. Set both phase offsets to half a turn. The two dials together gain half the wave's action. What happens on the next pass?

![The signed second reading is fixed by the first](twomirrors.png)

**They give it back.** The two passes of each cycle act like reflections, one about the initial wave and the other about the wave that the inverse would make from a central input. Two reflections rotate a point through twice the angle between their lines. Half transfer means a 45 degree angle, so the second outward pass starts with all the power in the branches. Half is left there at the turn. A positive power reading of one half means a *change* of minus one half.

## Four things an instrument can check

| What we can observe | What it tells us |
|---|---|
| [Nine pairs of signed changes](sweepagain.md) | A fixed three-mode wave has only a few frequencies in its record. A failed recurrence rules out that undisturbed model within calibration. |
| [The first total](twomirrors.md) | At common half-turns the two-reflection picture predicts all the later totals. A 70/30 tie at duration 4 gives +.50538 then −.51603 in simulation. |
| [Two directions of illumination](twopatterns.md) | A central pulse through the forward and inverse devices gives the two patterns needed for individual dials. A single forward picture can miss an entire unit of the initial action. |
| [The length of a run](twoorders.md) | A nearly complete transfer can keep looking steady. In the ideal lossless model even a tiny remainder eventually changes the average. |

![The two detectors can gain and lose at equal average rates](twoorders.png)

At duration 32 and initial share .10, port 1 gains about .355 of the wave's action per cycle on long average. Port 2 loses the same amount. In a real apparatus that second store would eventually run down. At duration 512 the simulated *total* still averages .944 after 4,096 cycles. Waiting longer and making each pass slower answer different questions.

## Where this leaves the explanation

The plane is geometry of coherent wave components. The same rotation is called amplitude amplification in quantum theory. We get a shorter calculation and a way to test the assumed reset. We still have to supply the wave, its action, the sweep and stable phases. No meter in this calculation makes a permanent click. Repeated readings of power in a wave experiment and repeated measurements that disturb a single quantum require different instrument models.

The smallest test uses one source, two signed readings, a half-turn setting and a control that actually prepares the central wave again. Calibrate for about half transfer on the first pass. Reuse predicts a reversal. Repreparation predicts another gain. Failure would challenge how the apparatus retains its wave. Success would be explained by ordinary coherent dynamics.
