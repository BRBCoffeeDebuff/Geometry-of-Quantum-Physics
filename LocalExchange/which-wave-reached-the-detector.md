# Which wave reached the detector?

[One pulse](../ONE_PULSE.md) · [Previous guide](how-fast-can-a-wave-go-dark.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Cover a surface with 64 little receivers. Make two preparations of light, each containing one photon. In the first, the photon occupies one wave pattern spread evenly across the surface. In the second, a hidden random draw picks one receiver. Every patch receives the same average light in both preparations.

**Can the receivers tell the difference?** It depends on when they throw away the relative phases.

![The blue curve loses contrast as more patches are illuminated. Bringing a known pattern into one mode keeps the green curve level.](warmfront.png)

## Three ways to read the same surface

Use independent uniform thermal backgrounds of .25 photons per mode and 60% power transmission. Compare each preparation to a blank. Contrast here means the probability of an alarm with the photon minus its probability without one. A value of .384 means an increase of 38.4 percentage points. The different readers use different false-alarm rates.

| Reader on 64 paths | One known pattern | One random site | Resource |
|---|---:|---:|---|
| Keep every site's count and choose the best rule | .05323 | .05323 | Local number measurements |
| Sort the wave into modes before counting, best rule | .38400 | .05323 | Stable interferometer |
| Add local signed measurements, threshold the sum's magnitude | .19358 | .00302 | Bright reference beams, calibrated phases and classical comparison |

* [Separate counts and sorted counts](warmfront.md) use the known thermal illumination channel. The entire distribution of separate counts is identical for these two inputs. A known coherent wave can be collected into one mode, leaving most of the noise in others. More generally, the square root of the photon's purity bounds the best contrast up to fixed factors. Purity measures how concentrated the state is among independent wave patterns.
* [Local signed readings](localsum.md) can preserve the distinction even when the light paths stay apart. Each reference beam selects a component of the wave. Add the readings in the right directions and the photon changes the spread of the sum. Turning all reference phases together leaves the test unchanged. Independent random reversals of the references can spoil the sum.

For two paths, the simplest check is to [count both outputs of a balanced splitter](warmfront-clicks.csv), keeping silence and double counts. At the stated efficiency and noise with .002 spurious probability per counter, a matched input gives .58483 probability of a click on the first side, versus .39322 after phase shuffling. No experiment has been run here.

## What if the detector already picked a place?

After the [scheduled physical output failed](aftermark.md), we tried a much simpler possibility. Let the pulse change one small part of a warm detector and leave. Could a later amplifier turn that change into an unmistakable mark?

* In a [classical array](oneflip.md) the evidence from different, noninteracting sites cancels in pairs in the variance calculation, even if the spins have long-range correlations.
* On a [quantum spin lattice](warmkick.md) the exact cancellation fails. A bound on how fast interactions spread still makes a single unknown local unitary disturbance invisible in the limit of many possible sites. The detector starts in equilibrium at fixed positive temperature. No earlier copy of its state, address, outgoing probe or lasting drive is available.
* [Forgetting the address](forgottenwork.md) can account for an entropy rise even though energy was supplied. This gives a bounded spin version of a prior frame-averaging argument. Rare disturbances of the entire surface break this conclusion even with the same mean work.

These are different preparations. A coherent photon spread over the detector cannot be replaced by an unobserved draw of a site just because their intensities agree. A powered detector may also prepare a special ready state.

## What geometry earned

A wave pattern is a direction in a space of modes. The squared projection onto a measured direction tells us how much of the one-photon signal that mode carries. This explains why a wide pattern may be a single signal, and why many equal local intensities can hide that fact. It is also the conventional optical calculation. It uses the radiation state, channel, phase calibration and measurement rule.

The [distance in wave space](fastface.md) and the [surface representation of wave history](../ActionScale/README.md) concern different mathematical objects. The latter is a way of encoding boundary data. Neither shows that light shortens its physical route by moving through a second time direction. There is still no derivation here of the action unit or why exactly one permanent outcome occurs.

Next ask how much physical reference light the local readers need. Ideal phase calibration was free in the last row of the table.
