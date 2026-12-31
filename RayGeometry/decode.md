# 34W · A readable location can coexist with a perfect wave

[Research record](README.md) · [Earlier work and test design](decode-protocol.md) · [Proof](decode-proof.md)

In the [two-excitation experiment](marks.md), recording which elements held the tones devastated the original receiver's chances of recovering the pair. To see what this means, try a different question. Can we recover **an unknown wave**, and can we change the receiver?

Store a single excitation that can be low, high or a superposition of those frequencies. Either tone spreads equally over eight elements. A detached register remembers the occupied site perfectly. The receiver cannot touch it.

The usual collective operation looks for a wave spread in phase across all eight sites. It succeeds on only one eighth of the marked inputs. But an alternative works perfectly. Move the excitation into the correct output frequency and put its old location in a separate blank memory. Do this the same way for both tones. Every possible wave emerges intact. The external site report remains readable.

**Why does this work?** The location gives away nothing about the tone. The extra memory allows eight initially distinct inputs to stay distinct after all eight sites have emptied.

![The benefit of auxiliary space depends on what the record reveals. With eight states, the energy transfer can be perfect even when the phase test fails.](decode.png)

## What if the location reveals the answer?

* Include the tone itself in the detached report. The receiver can still deliver all the energy, but the best score on the phase test is **50%**. An inaccessible copy of the low or high answer prevents the two alternatives from fully interfering.
* Keep a location-only meter, but route low tones to the first four sites and high tones to the last four. The site now gives the tone away just as completely. The best score is again 50%.
* Allow a superposition of no excitation and one excitation. A perfect location record has a distinct blank for vacuum. This alone reveals the difference, so the score again cannot exceed 50%.

With partially revealing marks, the overlap of the two possible marker states measures how much phase can survive. If their overlap magnitude is one half at every site, a decoder with all eight slots gets **75%**. The [calculation](decode-proof.md) also covers smaller auxiliary memories and unequal site probabilities.

## What is the phase test?

Give the receiver one half of a joint wave. One alternative has low frequency at the receiver and high at a separate reference. The other has high at the receiver and low at the reference. They have the same total energy. Prepare their equal sum. After recovery, recombine the output with the untouched reference to check that same sum. Count the trial as successful only if the array is empty, the output is present and the correct joint state is found. The opposite sign, an incomplete write and a missing output all fail the ideal test. This checks a channel on an unknown input. Preparing a known output regardless of the input cannot recover its correlation with the reference.

## The price of the improved receiver

With all eight locations equally likely the auxiliary memory ends with three bits of entropy. To reuse it locally, with no access to the external register, the ideal reversible work cost for erasing those bits in a degenerate memory at temperature $T_{\rm bath}$ is $3k_B T_{\rm bath}\ln 2$. A clean supply of blank registers can defer this cost. Recovering the inaccessible register would change the task. A simple linear splitter cannot perform the required conditional routing with a new memory. The control and readout are physical resources too.

## Experimental comparison

First calibrate equal site occupations and the absence of tone information at each site. Verify the marker states and their stability independently under both configurations. Calibrate auxiliary routing with known tone and site inputs, then check relative phase on held-out superpositions. Keep the external register out of the receiver. Use eight auxiliary states, the same output routing, and count all launches. Measure energy and the phase-sensitive projection on separate trials.

For the site-only and complete site-and-tone predictions of 1 and .5, [40 independent attempts per configuration](decode-test.csv) suffice for the specified threshold test at .01 bias and .01 one-sided risk per prediction. Reject perfect recovery below .75 and complete tone marking above .75, applying each test to its own configuration and requiring the full interval allowed by incomplete records to clear the cut. Source preparation, phase drift, stray mode correlations, leakage, gate errors, dark counts, loss and recovery must fit the calibration budget. The sample size excludes that calibration. An intermediate result may disagree with both descriptions.

The central principle is standard quantum error correction. The calculation measures how much auxiliary space is needed in this particular array. It does not explain why an external observer experiences a particular location or a particular tone.

[Rates](decode-data.csv) · [Biased sites](decode-bias.csv) · [Different tone profiles](decode-spatial.csv) · [Reproducible test](decode.py)
