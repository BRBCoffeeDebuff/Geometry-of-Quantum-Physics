# Three optical checks without trusting the retrieval

[Plan](../RESEARCH_PLAN.md) · [Prior results](threechecks-protocol.md) · [Proof](threechecks-proof.md) · [Simulation and trial](threechecks-check.md)

Suppose we know what goes into a memory and we can measure what comes back. We can briefly turn the phase of one body in the memory in proportion to the energy stored there. Everything else about storage and retrieval can be unknown, provided it works the same way each time.

Use two paths, A and B. Send a pulse on A or an equal coherent combination of both. Consider three ideal observations.

| Input | Extra phase for a full local deposit | Output on every launch |
|---|---:|---|
| A | None | A |
| Balanced | None | Balanced |
| Balanced | Quarter turn | Balanced with path B advanced a quarter turn |

Given the assumptions in the proof, **path B must put all its energy on the named body, and A must put none there**. On any coherent combination the chance of a full deposit is the squared amplitude on B. This resolves the ambiguity of the [two echoes](twoecho.md). An optical output suffices even if retrieval leaves other systems behind.

![A quarter-circle of phases has only one average as close to zero as the midpoint. A tilted storage basis can hide a large population error from the third test.](threechecks.png)

## Why it works

A fractional deposit can only advance the phase part of the way around the blue arc. The smallest possible overlap between an unchanged and a shifted stored state is the green distance. It requires equal weight at the ends. Now look at the output. The two balanced pulses in the table already have exactly this smallest overlap. Losing information during retrieval could make the states harder to distinguish. It cannot make them more distinct. The extreme distance leaves no freedom to hide a different phase in an unobserved record. The first input then pins down which path is which.

## Why we should hesitate to use it

The exact result is fragile. One perfectly reversible device has both baseline tests perfect and misses the quarter-turn projection on just **one trial in 10,000**, yet some inputs have a **10 percentage point** routing error. The current bound on all inputs is uninformative even with 20,000 flawless trials at each setting and our assumed calibration accuracy. This does not mean every such experiment has a large error.

The clock is still an intervention on the interior. A phase plate coupled to a path name instead of energy would tell us nothing about the deposit. The claim presumes quantum probabilities and a fixed input energy. A classical interferometer can match the three ideal output intensities while distributing energy continuously.
