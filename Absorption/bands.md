# 30D · Where does the spread in a pulse's energy go?

[Research record](README.md) · [Prior work and test](bands-protocol.md) · [Proof and numerical audit](bands-proof.md)

Suppose a lamp always takes 5 units of energy. A pulse comes in with energy spread continuously around 5 and 6. A clock in the apparatus can contribute or keep the difference. But what takes the extra .06 when we consider the part of the pulse at 5.06?

**Some outgoing part of a closed receiver must accommodate the spread.** If the lamp and the rest of the apparatus can end only at isolated energies, exactly zero of a continuous pulse can leave a permanent payment with the signal gone. A perfect match at the central color has zero weight in a continuous band. This is a standard spectral fact. It applies between initial and final free systems. It does not prohibit exciting an atom momentarily, or detecting a pulse while exchanging energy with an environment.

Now give the clock a continuous range of possible final energies around each original level. Compare that with leaving the clock levels discrete and giving the same spread to the lamp itself.

| Receiver | Correct | Wrong | Blank | Energy gained by the lamp on acceptance |
|---|---:|---:|---:|---|
| Both restricted to isolated levels | 0% | 0% | 100% | No payment |
| Clock accommodates the full spread | 81.25% | 6.25% | 12.5% | Exactly 5 |
| Lamp accommodates the full spread | 81.25% | 6.25% | 12.5% | 5 plus the offset within the band |

These are the best correct rates for a specified four-level initial clock. The two pulses differ by a half-beat delay, which reverses the sign between the two colors. Either working receiver can instead give 75% correct with no mistakes by declining ambiguous cases. **A timing record cannot identify which part of the surface took the spread.** A separate measurement of the lamp energy can.

![Correct fraction as the available width changes and false detections from discrete samples](bands.png)

Narrow the bands but keep both outputs discrete. The score stays at zero for every positive width. Replacing them with two perfect spectral lines changes the model and gives the [line result](deposit.md). The plot on the right shows what can go wrong in a simulation. Counting a grid point as a physical line produces a spurious detection rate. Moving the grid half a cell makes it disappear.

## A test with a deliberately restricted receiver

Use a heralded one-excitation pulse with equal flat bands at 5 and 6 of full width .40, in units of the energy gap. Choose either arrival with probability one half. Prepare the reference with equal coherent amplitudes at 1, 2, 3 and 4. Require one exclusive time label, an empty outgoing signal and the lamp payment of 5. Log both lamps, blanks, inaccurate labels, coincidences and residual signal on every launch. The tested constraint is the **combined physical width** of the allowed final energy near each matched total. A width of at most .24 gives at most 48.75% correct. Width .32 permits 65%. A display rounding to 5 can mask real lamp variations. It cannot increase the width available to the interaction.

Verify the incoming spectrum and relative phase, clock purity, final spectral support, lamp resolution, source number contamination, isolation, recovery and vacuum sensitivity with separately calibrated inputs, delays, blanks and double pulses. Hidden energy exits and broadened lines are the principal threats. Include any real meter width in the .24 allowance. For example a .24 reference band **plus** a .08 meter band can defeat this ceiling. Bound stray probability outside the assumed model and all other errors in the joint score by .005 or withdraw the comparison. Finite spectroscopy alone cannot certify exact point support.

One predeclared test gives **100 or more joint successes in 171 independent launches** as the rejection event, size at most .00962 and design power .9566. [Exact tails and simulations](bands-cost.csv). No trial is dropped for incomplete absorption. This tests the restricted receiver. Ordinary closed quantum mechanics predicts the same bound. With an external clock and unconstrained storage the two orthogonal pulses can instead be read perfectly. Classical coherent mixing carries the same amplitudes and requires an additional model for discrete reports.

**Decision.** Retain the energy accounting and the warning about numerical grids. We had to supply a time reference, quantum probabilities and the conversion between frequency and energy. None follows from a shortest path. If a surface can take every incoming energy, the next issue is how much phase information its initial clock must supply.
