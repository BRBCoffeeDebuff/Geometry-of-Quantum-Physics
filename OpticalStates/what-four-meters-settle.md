# What can four meters settle?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-one-fluctuation-fixes.md) · [One pulse](../ONE_PULSE.md) · [Replay](#replay)

**Could we learn the rule for a whole family of experiments by watching just one?** Sometimes, and the decisive detail is the size of each individual reading.

## Try it with four needles

We can prepare two independent wave shapes and sort their superpositions with a mixer. A point on a globe tells us how much of each shape to use and their relative phase. The four meters look toward the corners of a regular tetrahedron on that globe. The total signal always adds up to two, in units chosen for this experiment.

On every trial two needles rise high and the other two stay low. All six pairs come up equally often. Can you predict what happens if we rotate the mixer?

| High and low readings | What we can conclude |
|---|---|
| About 0.789 and 0.211 | Two different sources match **every** record. Turn to an occupied axis and one source sometimes gives two while the other always gives one. |
| Exactly 1 and 0, with a fifth unused mode available for mixing | The entire family of probabilities is fixed under the conditions below. Even the equal pair frequencies follow without being supplied. |
| Exactly 1 and 0, only four accessible modes | With equal starting frequencies, one extra turn measures precisely what could still be missing. The one-setting question remains open in this case. |

![Why the whole histogram can mislead, and what a change of setting uncovers](noiseshape.png)

The crucial assumptions are that we can measure every orthonormal sorting, unused input directions are truly empty, readings are nonnegative and conserved, and the **joint** statistics of untouched meters stay unchanged when only the other outputs are remixed. The laws concern simultaneous readings. We never need to specify what all incompatible meters would have shown on the same trial.

## What an empty mode buys

In the [five-mode argument](wholeframe.md), mix one of the four outputs equally with the unused channel. A geometric consistency argument rules out positive readings at both new exits while one of the original others reads one. This forces each full wave direction to carry the same amount when tested directly. In every other setting the probability of two particular exits is then the squared area spanned by their two projected directions, including their lengths.

The ordinary fermion calculation starts with two occupied orbitals, takes the determinant of their overlaps with the chosen exits and squares its magnitude. That calculation is shorter. The longer proof shows which detector assumptions can substitute for the rule about fermions. Two ordinary identical photons can instead arrive together. No change to the geometry of the mixer alone chooses between these preparations.

## A test with exactly four modes

Choose two meters and mix them equally, adjusting phase so the occupied parts reinforce at the first. Leave the other two untouched. The [double-reading rate](fouronly.md) at the first meter equals the variance on one occupied axis divided by $2\sqrt3$. For example, a variance of 0.10 would require a rate of 2.89%. A true zero rate would settle all the probabilities. In finite data, 2,000 independent launches without a double could limit the variance to 0.00965 at the stated sensitivity and confidence, **conditional on** the exact initial calibration and apparatus assumptions.

What if those assumptions are imperfect? A [fluctuating source](unsteady.md) can pass a corrected spread test with full means 1.04 and 0.96. [Three axis variances](noiseshape.md) bound the noise all over the occupied globe. A [continuous score](wholeframe-check.md) handles small departures from binary readings in the five-mode test. No finite calibration verifies consistency over all untried settings.

## How the time surface enters

The [wave calculation](../ActionScale/boundary.md) draws a pulse along the edge of a sheet and fills the sheet with the smallest possible total squared slope. The minimum for the difference between two pulse histories is a squared distance. The boundary determines the interior, a concrete version of the [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question). Depth measures smoothing. No extra direction in spacetime is required.

The four-meter problem puts this geometry to work. A residual variance would force some double readings to appear at least linearly with a tiny turn. Can a light pulse tell the apparatus that the dial has moved?

If the control consists only of a [time shift of a fixed finite-energy pulse](delaycusp.md), the squared distance grows more slowly than the delay near zero. A detector whose probability of a new event is bounded by that squared distance times a fixed sensitivity cannot produce the required onset. A simple random threshold can violate the sensitivity bound. Drawing a minimum surface for a single probability curve also fails to rule out the onset.

A [noisy dial reader](noisyangle.md) illustrates another limitation. Ordinary Gaussian blur keeps an impossible event impossible for every angle when the reader is fixed. This explains too much darkness. Some pairs must disappear when the occupied modes are perfectly aligned, and the same reader cannot make that happen while keeping those pairs possible at the tetrahedron.

## What the investigation still owes

We can now tell when **one observed pattern** forces the relative amounts and all other pair probabilities. The pattern itself remains an input. We chose half the conserved total as one unit. Doubling the total doubles this unit. There is no derivation of a universal action, of why a permanent record is written, or of the difference between light and matter from the wave surface alone. The next test asks whether a physical cost for simultaneous excitation can supply the missing initial pattern without putting two particle labels into the model.

## Replay

From the repository root, with the [recorded dependencies](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_fourmeters.py
~~~

The [verifier](verify_fourmeters.py) runs Notes 57Y–58D in a disposable directory and checks seven tables and six figures against the repository. These are mathematical results and simulated or enumerated comparisons. No detector data were collected.
