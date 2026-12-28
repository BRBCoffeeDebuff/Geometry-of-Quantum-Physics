# 27L · Could the vibration just be an arrow?

[Research record](README.md) · [Prior work and fixed comparison](shadow-protocol.md) · [Proof](shadow-proof.md) · [Instrument and simulation](shadow-test.md)

Draw an arrow on a piece of paper. A friend puts down a ruler in a random direction and reads how far the arrow reaches along it. You can redraw the arrow on every trial. Make it very long, change its direction or use dice. The one rule is that your friend chooses the ruler's direction **after** you draw.

Can you imitate a light mode carrying one quantum, measured this way? **No, if more than half of the single excitations survive and the reading really is a linear projection.** At half survival there is an exact recipe using ordinary random arrows. It works even if every ruler angle gets recorded.

![Arrow projection, the two closest distributions and a bounded score](shadow.png)

## Try the numbers

Take a pulse which, following an earlier tag, has a 95% chance of containing one excitation and otherwise contains none. Measure the electric field against a strong reference wave with a fresh random phase. Set one unit to the root mean square reading for vacuum. A single measurement gives one signed number. We need many independently prepared pulses.

* A reading of 0.4 in either direction scores zero. A reading of 1.1 scores one. A very large reading scores about 0.707. [Here is the exact rule](shadow-proof.md#the-ruler-score).
* A short arrow misses the scoring region too often. A long arrow often lands where the score has dropped. The rule balances **every** length from 1.5302 up to infinity at the same mean score, about 0.707. No other length does better.
* Ordinary quantum theory gives 0.815. The difference of 0.108 is the **largest possible gap** for any score from zero to one in this ideal test. We found an explicit imitation that comes this close. This is a distance between probability laws. It does not identify which particular readings came from a quantum.

With 55% survival the optimal gap shrinks to 0.00246. In the calibration example even that real mathematical difference is too small for our conservative decision rule. If the arrow can anticipate the angle, it can give 1.1 every time. If the meter computes a different response for each setting from hidden data, the ruler argument also fails.

## What became simpler?

In [the previous test](repeat.md) a classical device could hide a label by moving the arrow very far. Here we allow **arbitrary** arrow lengths and discard that device, its Gaussian reference assumption and its 31 calibration radii. The price is a trusted linear field readout and independent late phase choice. Finite phase settings require a separate bound.

The familiar quantum derivation is short. The vacuum amplitude is Gaussian. The first excited amplitude is the same Gaussian multiplied by the reading in these units. Square and mix the two distributions with the measured loss. The hard part was giving every positive classical distribution its best chance. Existing experiments already test phase-space positivity. Our calculation concerns how closely this particular observed distribution can be imitated.

This limits the idea that light carries just a pair of ordinary phase components whose values the detector reveals. A geometric theory could still describe measurements using a change of state, an extra apparatus variable or a different space of states. We have derived neither the existence of one excitation nor its energy here. The source, scale and tag use conventional physics. No new observation is claimed.
