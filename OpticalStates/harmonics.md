# 37M · One clock-shaped pulse, six colors

[The route so far](chain.md) · [Proof](harmonics-proof.md) · [Measurements](harmonics-check.md) · [Earlier work](harmonics-protocol.md)

Can we test whether red and blue light pay the same amount of **action**? We need to compare energy divided by angular frequency. If a single excitation at twice the frequency carries twice the energy, those ratios agree. Fix the proposed action step independently.

## Prepare the pulse

Draw a sine wave around the edge of a disk. Slide the time marks together on one side and farther apart on the other using a symmetry of the disk. The wave now contains many harmonics. In the [minimum surface picture](clock.md) we know the fraction of the action assigned to each. Build a pulse containing the first six and normalize its strength again.

Give it six different time origins, equally spaced around the circle. These shifts give each harmonic a distinct pattern of phases. Even if a meter mixes the six colors internally, a direction completely hidden at one time origin can show up at another.

## A single average after calibration

Use a meter that has passed the [two split comparisons](again.md) over a range of weak waveforms. Set the mean input occupation to one. Give a total reading of zero a score of 1. Each extra action step halves the score. Square the score and subtract about .7788 times the original score. Average this number over all trials.

An individual result may be negative. The **predicted average** cannot be negative under the stated split rules. Any elementary payment differing from the proposed step raises it. If the average vanishes exactly, every represented mode must give the same step. A second argument then gives the correct total on all the represented inputs, including superpositions.

![Three six-harmonic pulse shapes and their sensitivity to an incorrect step. Equal weights protect the weakest color better.](harmonics.png)

## What survived the comparison?

A clock-shaped pulse works. **Any pulse with all six harmonics works.** Equal contributions make the weakest color much easier to test. In the example, doubling the sixth color's step changes the average by .000442 with the first disk shape and by .004744 with equal contributions. Our assumed calibration error could hide the first difference.

Ordinary quantum optics predicts zero immediately by adding the independent Poisson occupations on a coherent wave. The extra argument asks whether a meter that passes those tests must give the same total on unfamiliar inputs. The answer uses strong assumptions about splitting and the optical states. An earlier [two-brightness comparison](finite.md) is simpler if the input mixtures and the unit of energy are already trusted.

The time geometry supplies a way of designing the pulse. It does not force the test to give zero. The numerical value of the step, where the energy goes and the origin of one lasting outcome all need more physics.
