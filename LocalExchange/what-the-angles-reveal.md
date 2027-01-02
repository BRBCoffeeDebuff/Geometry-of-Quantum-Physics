# What do the angles reveal?

[One pulse](../ONE_PULSE.md) · [Previous guide](can-the-meters-name-the-winner.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**For a short enough sweep, the branch angles reveal exactly what the branch powers can hide.** In the model's time units the proof covers every duration above zero through 4. This includes a pair of preparations with identical signals on all four power meters and different winners.

![Mixing with a quarter-turn reveals a phase difference](phaseorder.png)

## One extra comparison

Take the two waves that gave the same reading. Correct for the apparatus offsets, rotate one by a quarter-cycle and mix them equally. Before mixing, the two power fractions were .16812 and .16812. Afterwards they are .21628 and .11996. For the other preparation the two outputs exchange places.

The reason is familiar from a pair of hands on a clock face. During the interval after a piece of wave enters a branch, a higher frequency accumulates a larger phase lag in our convention. Each branch receives many such pieces. We proved that in this sweep the total angle turns steadily with frequency and stays within half a revolution. The order of the angles therefore gives the order of the frequencies. The assignments of frequency and gain remain assumptions.

## How much can we learn?

| Observation | Result in this model |
|---|---|
| [A noisy set of powers](noisypair.md) | Near assignments can be confused even with extra help. The bound assumes independent calibrated Gaussian errors. |
| [Two mixer powers](phaseorder.md) | Their difference orders the two branches. A longer sweep can get the order wrong. |
| [All relative angles](readangles.md) | For known gains, the full list of initial shares is uniquely determined during the proved window. Unknown offsets destroy this guarantee. |
| [A reconstruction from a wrong guess](solveangles.md) | Correct the predicted angles and shift the frequencies together to restore the total. This converges from any feasible guess. |

![The same shares recovered from different guesses](solveangles.png)

## What this adds to the end-to-end explanation

The order that seemed hidden is present in the outgoing wave, provided the model has already put that order into its branch frequencies. The phase comparison is simpler than undoing the whole sweep. It still requires a coherent observation. A complete list of angles cannot be read from a single unknown photon.

No physical distance through time has been shortened here. The useful geometry is in the relative rotations of the outgoing waves. Classical and quantum amplitude calculations agree. The reason for the initial ensemble, the interaction that assigns detunings and the creation of a stable record carrying a universal amount of action remain open.

The next comparison should restrict the experiment to a single quantum and ask how well even an ideal instrument can distinguish those two launches.
