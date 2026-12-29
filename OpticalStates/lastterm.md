# 41S · A traveling wave that breaks the angle rule

Could the [four-pair obstruction](fourlinks.md) be an artifact of choosing a state that no single traveling wave can represent?

**It survives that test.** One neutral density wave in one stream has exactly the four required amplitudes. For the example with a requested angle of 0.20 radians, its strongest single move has amplitude 0.98007 and the three weaker ones each have amplitude 0.11470. The source still needs at least 0.21259 units of integrated spectral half-width divided by $\hbar$ under the stated finite-register controls.

## How to specify it

Use the first four [pulse shapes](whichwave-proof.md) at one time and width. The four wave amplitudes, rounded, are

| First shape | Second | Third | Fourth |
|---:|---:|---:|---:|
| 0.644783 | 0.533343 | 0.382060 | 0.392213 |

These numbers describe **one wave** in a convenient basis. They differ from the four strengths of particle and vacancy pairings. To find those strengths we split each frequency equally among all ways a particle and vacancy could share it, then change orbital coordinates to isolate independent pairings.

![The designed pulse and the simple truncation look similar. Only the designed pulse has three equal weaker singular amplitudes.](lastterm.png)

A simple geometric progression almost works. After normalization the two pulses have 98.33% squared overlap. Yet the weaker strengths for the simple version range from .0530 to .0977. Fixing the last term before normalization makes all three exactly equal.

## What did the geometry earn?

Known mathematics about matrices built from sums supplies a short construction. Combining it with a constraint on physical interactions rules out the simple angle rule for a specific traveling state. The pulse definition is exact. A time-local source that can implement the required orbital controls has yet to be demonstrated. This fermionic density wave is a model of a traveling excitation. It does not identify that excitation with a photon in vacuum.

[Derivation](lastterm-proof.md) · [Checks and limitations](lastterm-check.md) · [Prior work](lastterm-protocol.md) · [Index](README.md)
