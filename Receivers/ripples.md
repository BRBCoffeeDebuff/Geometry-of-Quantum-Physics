# 32P · Count the seats or count the waves

[One electron arrived](leviton.md). Does that give one quantum of the wave carried by the electronic density?

Start with a full row of seats. Move the top of the row up by one and keep the new arrangement completely still. Relative to the old row you have added one occupant. Relative to the new row there is no wave at all. A pulse can also set the row oscillating. The steady addition and the oscillations use different parts of the energy budget.

![One extra charge and a varying number of density oscillations](ripples.png)

In the ideal model, take the clean pulse from [the disk example](leviton.md), at parameter .6. It always supplies one extra electron. Measure the total number of **neutral density quanta** in the charged system. In 64% of runs there are none, in 28.56% just one and in 7.44% two or more. The remaining half-spacing of energy in the quiet case belongs to changing the charge. The other drive sometimes makes a vacancy, yet has **exactly the same distribution of every density-mode count**. Its oscillations have the opposite sign. A phase-sensitive current measurement against a common time reference can distinguish them.

## Where the explanation gets shorter

One phase around a circle supplies a winding and a changing part. Winding labels the charge of the filled edge. The nonconstant voltage harmonics supply the wave amplitudes. Squaring loses the difference between the two signs. This is a useful separation of what the two instruments can see. The conventional calculation is equally short once the electron system has been rewritten in terms of oscillators. That step assumes filled fermionic states, exclusion, a linear ladder and a quantum measurement law. It is called bosonization.

The [derivation](ripples-proof.md) also works directly with the single added electron and the single missing electron of the two respective reference rows. A useful failure case is the removal of the exchange signs. The numerical wave states then fail even to have unit norm. At the other extreme, making a pulse sharper increases the number of waves without changing the added charge. No choice of classical phase drive in this model gives a probability above **36.79%** for exactly one density quantum.

## A proposed check, with a limited conclusion

A neutral density excitation is a motion of the electrons. Getting light out requires additional hardware. Suppose an ideal resonant converter transfers the first eight oscillations to empty radiation modes at the same frequencies. Gate a number-resolving detector once after each independent reset of pulse A. Retain silence and multiple counts. With per-quantum efficiency .8 and independent Poisson background .002, the predicted probabilities are 69.84%, 25.07% and 5.09% for zero, one and more than one. A guaranteed single quantum wholly within the band would give 19.96% silence. Calibrate the converter and counter mode by mode, verify the temperature and phase response, use blocked gates for background and separate launches beyond recovery. Unobserved modes and imperfect swaps can also cause silence. If residual absolute error is bounded by .03, more than 40% silence in 256 trials rejects the fixed in-band quantum. The one-sided Hoeffding bounds are $3.5\times10^{-7}$ for false rejection and below $10^{-15}$ for missing the coherent prediction. These are targets contingent on the instrument. No such device or raw data is claimed.

[Reproduction instructions](README.md#replay) · [Prior work and comparison](ripples-protocol.md) · [Model curves](ripples-data.csv) · [Synthetic record](ripples-test.csv) · [Code](ripples.py). The two numerical descriptions agree to better than $10^{-9}$ over the checked grades. Both are quantum calculations. A classical wave with Poisson readout matches these particular count records.

**Decision.** A charge and a wave quantum can differ even in an exactly solvable model. Remove the restriction to voltage preparation next. Can an individually prepared electron do better, and what temporal shape would that permit?
