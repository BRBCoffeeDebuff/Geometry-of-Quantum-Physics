# 27E · How far apart can two parts of a pulse be and still matter?

[Research record](README.md) · [Literature and frozen comparison](range-protocol.md) · [Proof](range-proof.md) · [Checks](range-test.md)

Imagine sending two flashes down a guide, the second twelve pulse widths behind the first. They have perpendicular polarizations. Reverse the sign of the second flash. Will the average arrival time change?

**It depends on whether the guide can bring the flashes together.** If you can delay the early flash by twelve widths, the two waves meet. Now they add or subtract according to that sign. Give their sum one more width of travel time. All the energy goes through either the slower or the faster output. Changing the sign moves the average by **one whole width**.

Now restrict the total extra delay to four widths. You can use as many splitters as you like, in any polarization directions, with the same operation at every instant. Every section must be lossless, with no loops or extra dispersion. A little of each Gaussian tail still overlaps. How much could a clever sequence of sections do with it?

![Separated flashes, an upper bound for any permitted short guide and synthetic mean clock readings](range.png)

**The mean can move by less than 0.000160 widths in any such guide.** At a width of 10 picoseconds that is below 1.6 femtoseconds. The longer test shifts it by 10 picoseconds. The proof bounds the whole class, including guides we never simulated. We did not show that the upper limit can be reached.

This result survives a check that matters for light. A perfect Gaussian model extends to unphysical negative optical frequencies. We can change the pulse slightly to use only positive frequencies and keep the stated bound.

## What an exact clock could learn

The useful geometry compares the polarization of the wave with itself a little earlier. Add up those comparisons across the pulse. They describe which delayed parts can reinforce one another. [With discrete slots](lag.md) there are only a few gaps to check. In a continuous model every gap up to the delay limit can matter.

A strange qualification follows. If the optical spectrum has a lower edge, a perfectly exact continuum of short-delay comparisons mathematically determines all longer ones. That requires infinitely precise information. Our example gives almost indistinguishable short-delay means and a large difference in the long experiment. More widely separated flashes can make the short differences arbitrarily small, even at fixed spectral bandwidth. A finite list of mean readings cannot recover the whole unrestricted family of continuous pulses.

## What changes if we allow more apparatus?

A filter can leave every spectral intensity untouched and still hold some frequencies up longer than others. Such a filter needs information about how much energy is present at each frequency. The polarization comparisons alone can miss that information for mixtures. In the [worked control](range-test.md) a resonance delayed two unpolarized inputs by about 1.69 and 0.21 widths. A guide made only of the prescribed splitters and relative delays gives them identical means.

For **all** smooth stationary lossless filters in the model, one initial mean and the full polarization and energy matrix at each frequency are sufficient. They are necessary in the sense that if either differs, some allowed mean test can detect it. These data still miss some pulse shapes and do not assign a particular timestamp to an individual launch.

**Decision.** Geometry has simplified which comparisons we need to keep. The ordinary calculation remains shorter for a single apparatus. Neither account chooses one history or derives a detector's probability law. The next test should return to that law. Which parts of the timing calculation remain if we withdraw the assumption that a squared wave amplitude is the probability of a record?
