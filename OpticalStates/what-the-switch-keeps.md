# Where does a light pulse keep time?

[Research plan](../RESEARCH_PLAN.md) · [One signal](one-signal.md) · [Previous guide](what-one-port-knows.md) · [Reproduce this series](#evidence-and-replay)

The timing pattern can live **in the relation between a pulse and the apparatus that shaped it**. A complete record of the light alone can miss that relation. That is the biggest qualification we found to the idea of describing a quantum experiment by a single surface.

## One measurement you can picture

Imagine a switch that can turn a beam sideways. Light arrives steadily throughout a cycle. The switch must start and finish pointing straight ahead. Ask for half of the incoming light to turn sideways over the whole cycle.

A meter opens slowly, reaches full sensitivity in the middle and closes slowly. How much light does it see?

| What the switch does | Sideways in total | Accepted by the meter, out of all incident light |
|---|---:|---:|
| Stays halfway open, breaking the starting condition | 50% | 25% |
| Minimizes the surface cost at the specified speed limit | 50% | 30.217% to 32.800% |
| Takes a particular slower turn and returns | 50% | 33⅓% |
| Uses the full speed budget on a triangular angle sweep | 50% | 37½% |

These are calculations for a flat pulse. The gate is a squared sine, and speed means root mean square angular speed, with ceiling one half in cycle-angle units. [The exact test](switchgate-proof.md) gives the waveforms, proof and what happens if the controller is only approximately optimal.

![How two switches sending half the light sideways can give different meter readings.](switchgate.png)

For an ordinary wave, the meter integrates intensity times sensitivity. For one photon in a specified wave, the same integral gives the chance of acceptance. The distinction between a continuous flow and an individual detection remains in those starting assumptions.

## Why a surface enters the calculation

Trace a circle once around the cycle. At each point write down the two wave amplitudes emitted for one specified input. Now extend those boundary values into a disk in the smoothest possible way, minimizing the integral of squared slopes. The middle of the disk is a mathematical way to compare times on the rim. We have supplied no physical propagation law in that extra coordinate.

A component that turns around its phase circle three times costs three times as much as one that turns once at the same amplitude. The reason is that the higher harmonic also dies away faster inside the disk. Sort a pure incoming tone into outgoing colours and measure the **average number of frequency steps moved**, counting either direction as positive. The same sum appears. This is a concrete interpretation of a distance on histories. The ordinary Fourier calculation gives it directly.

Three distinctions matter for a geometry-first theory.

1. Returning a switch to its starting point can leave a complete history written into a passing pulse. Even returning a stored optical state perfectly can leave a bit in a separate memory. [The examples](closedmixer.md) identify the missing variable.
2. [Without a speed limit](cheaploop.md), a return at one instant costs arbitrarily little. With a limit, the best intensity rises and falls once, symmetrically. Averaging intensities proves uniqueness. For the half-transfer example the minimum is [between .0796751155 and .0798305718](onehump-proof.md). Those are dimensionless costs of the specified column.
3. The [positive-frequency correction](spectralprice.md) protects the mean absolute shift at a high carrier for the even switches studied here. The net energy transfer can vanish while this distance stays positive. Squared shifts can still be wrong by a factor of two for a family of increasingly rapid weak ripples.

**Two different minimizations are involved.** For every history the smoothest filling is a convenient identity. The claim that a physical device picks the cheapest history among all possible histories is a separate dynamical hypothesis. An experiment with a switch programmed by the investigator cannot establish that principle.

## Move the clock across the measurement boundary

Now make a **different finite experiment**. Choose [nine exact colours](gateclock-target.csv) inspired by that switch. Give the incoming photon a definite energy. Let an energy-conserving apparatus distribute it among the colours. A clock width counts how many consecutive energy levels span the initial coherent drive, allowing extra empty levels and energy-dependent couplings.

| What we can read | What the mathematics requires |
|---|---|
| Spectra in both paths and one timed reading of the light | [Three initial clock levels](gateclock.md) suffice and two fail. A more restrictive drive model needs unlimited width for the exact reading. |
| The same spectra with two timed readings of the light | [Five levels](dualclock.md) are necessary and sufficient. The exclusion margin is just .144 percentage points for one combined test. |
| Compare the phase of the light **with that of the drive** | [One initial energy in each](commonclock.md) suffices. The pattern can be entirely relative. With a trusted joint measurement, the total-energy check can reveal entanglement. |
| Interfere two identical, independently prepared photons | [Exact purity bounds](twopulse.md) for this spectrum replace the timed gate. With definite-energy drives, independent uses give 4.99% separate exits. Reusing one drive can give zero with the same individual light states. |
| Tell a synchronized train from one given a common random time shift | [No clock means no information](morepulses.md), for any train length. One two-level clock gives at most 75% correct guesses at equal priors. |

The first two tests assume the light leaves the drive behind and a separate time standard is available. The third deliberately changes that condition. The fourth and fifth show why a long record of light alone may still be insufficient. These results rely on known reference-frame physics, quantum state composition and calibrated measurements. A source of definite energy is not the same thing as a phase standard.

![The timed reading can reappear in a joint measurement. Discarding events outside the chosen energy could falsely suggest entanglement.](commonclock.png)

## Decision for the research program

* **Keep the surface interpretation.** It ties together a time history, a geometry of wave amplitudes and a measurable frequency distance. It gives a simple account of why rapidly changing variations can cost more.
* **Reject the inference from a small cost to a full device history or a definite amount per click.** The choice of speed budget, the drive's quantum energies, a prepared excitation, a measurement law and who holds the reference are independent physical inputs here. A shared clock can change the interpretation while leaving the optical spectrum fixed.
* **Use ordinary quantum optics for the shortest prediction of a specified apparatus.** Fourier analysis, the exchange law and tracing out inaccessible systems give the records directly. The geometric minimization makes an extra shape prediction only with an extra controller principle. No observed departure from quantum mechanics, extra time dimension, gravitational holography or microscopic derivation of the action quantum has resulted.

An economical first test of the minimum hypothesis would be the gated power reading above on a device with a separately justified optimization law. For the timing question, compare fresh and reused drives using matched source pairs. Neither test presently has laboratory data here.

The next mathematical constraint is simple to state. A ladder high enough to supply **any one chosen train length** may fail for longer trains at fixed stored energy. Before interpreting a long common-phase record as evidence of a self-sustaining clock, include the events where the drive reaches its lowest or highest available energy.

## Evidence and replay

30 December 2026 UTC. Series began at local commit `e6b9f0142acda558766d59ee6e7b2a65fc275ca1` on the research branch. Each linked note has a literature checkpoint, derivation, failure cases and reproduction details. The integer certificates for [the minimum](onehump_exact.py), [time gate](switchgate_exact.py), [clock width](dualclock.py) and [purity](twopulse_exact.py) can be checked separately.

From the repository root in the [recorded Python environment](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_switchclock.py
~~~

The [verifier](verify_switchclock.py) reruns Notes 53K–53T in dependency order in a disposable directory. It reproduced 37 tables and 10 figures byte for byte. This checks implementation consistency. The experiments described above are proposals.
