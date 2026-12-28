# 33E · How little of a large system must we measure?

[Research record](README.md) · [Frozen comparison and earlier work](local-protocol.md) · [Proof and error bound](local-proof.md)

Imagine a row of interacting spins. Flip the first one. Its cost can depend on the next spin, which in turn can depend on the rest of the row. Must we measure every spin to check whether the cost is always the same?

**For an exact thermal preparation, the first spin and its direct neighbor are enough in this chain.** They may be strongly correlated with everything farther away. More generally, include every site in an interaction term that can change when the operation is applied. The theorem assumes a known pattern of interactions. It does not need their numerical strengths for the exact check.

![In the nearest-neighbor chain a two-spin test retains a visible signal. The full swap falls below threshold and the first spin by itself always misses the effect.](local.png)

## A worked example where looking too close fails

At the first spin specify a nominal change of one unit. Let its neighbor change that cost by plus or minus .7. For a static neighbor the possible costs are .3 and 1.7. A symmetry still makes the apparent thermal populations of the first spin fit a cost of exactly one, at every temperature. The correlation between the two spins holds the missing information.

Now allow the neighbors to move quantum mechanically. In the six-spin [calculation](local-data.csv) the true energy changes must be computed between states of the whole chain. At the chosen temperature about **98.6% of successful upward attempts** miss the proposed cost by at least .25. This percentage comes from diagonalizing the specified model. A local rejection alone would not establish that percentage.

| Which spins are compared between two copies? | Expected score | Above .004? |
|---|---:|---|
| First spin | 0 | No |
| First two | .01508 | Yes |
| All six | .00279 | No |

A perfect measurement could detect either nonzero score. With a finite threshold the larger experiment can be worse. The score is a distance between thermally weighted transition matrices. Including unrelated or weakly related variables can dilute it.

## Why the local check works

A thermal state gives a definite direction to an error. If the true cost exceeds the proposed one, the final state is less populated than predicted. If the cost is smaller, the final state is more populated. Multiply the two errors with the appropriate sign. Every term is nonnegative. They cannot cancel.

The energy change operator has support only where the operation affects the interactions. That lets the same sum be evaluated against a reduced state on this region. If the local mismatch is exactly zero, the global sum has to vanish. Every active transition must have the proposed cost. The [technical note](local-proof.md) gives this argument without a classical picture of static neighbors. In particular the reduced state need not be the thermal state of an isolated two-spin system.

## What would an instrument do?

Repeatedly prepare two independent copies of the chain at the same temperature. Exchange just the first two spins between copies in the [three batches of the previous test](swap-proof.md), keeping both exchange signs and every failed attempt. Use the local transition and its reverse. No measurement of the distant spins enters. A known local state from ordinary tomography could replace this exchange. Check the interaction range, temperature, thermal preparation and gate effects independently. Residual couplings during the readout could change the operator being tested.

With 4,194,304 pairs per batch and total absolute bias at most .0005, the [simulated estimate](local-test.csv) is .01550 at coupling .35 and .000144 at zero coupling. Coupling .05 falls below threshold. An [explicit stationary state](local-broken.csv) with the wrong thermal weights gives zero even at coupling .35. The conclusion needs actual thermal equilibrium, and a finite result below threshold cannot certify a perfectly fixed step.

**Assessment.** This removes the need to isolate or measure the exterior. It adds a known interaction region and retains the global Gibbs assumption. The exact inference is shorter than reconstructing the full Hamiltonian. For a known Hamiltonian the conventional calculation is shorter still. Compute the commutator of the energy with the proposed operation. This is a test of which changes have a given energy. It does not derive the quantum of action or select a unique detector.

[Replay](README.md#replay) · [Solver](local.py) · [Figure code](local_plot.py)
