# 32X · Put the counter and the interference test together

Imagine a source that often reports one visible wave quantum. Can it also produce the same wave over and over? [An exact calculation](purity.md) answered this for perfectly pure waves. A laboratory needs a test with room for error.

Consider a ring where the receiver misses the first 63 harmonics and resolves all the rest. Each launch adds one electron over a filled sea without leaving any vacancy below the original edge. Its energy can be uncertain, and the input can be a mixture. We found the following constraint within this model.

**If at least 82% of launches give exactly one visible quantum, the purity of those singles is below 59.13%.** A pure state would have purity 100%. A single wave shape can account for at most 71.36% of the singles in this example.

![The rate bound on purity and the implied floor on coincidences](ratepurity.png)

## Why the counts constrain the shape

High count rates require the electron energy to be close to a particular range. At fixed total energy, each extra step taken by the visible wave leaves one fewer for the slow waves. That gives the slow waves a clue about the visible frequency. Two independent visible waves then need not match.

The [proof](ratepurity-proof.md) turns the clue into a bound. Draw one table with visible frequency down the page and leftover energy along the top. Each possible input energy occupies a diagonal. A repeatable pure wave would require all rows to be proportional. One diagonal can supply only a limited part of such a pattern. Optimistically fill in the most productive diagonals first. Even this overestimate rules out high purity at high count rate. The [exact calculation](ratepurity.py) uses 85 diagonals to certify the quoted bound. It proves that the remaining infinitely many cannot improve the overestimate.

This also clarifies the very long ring. Even allowing arbitrary coherent combinations of energies, **approaching the best count rate forces purity toward zero** as the harmonic spacing vanishes at a fixed positive floor. This extends the earlier fixed-energy example. At lower rates the bound can become uninformative. It leaves the exact trade at intermediate purities open.

## Two readings, one rejection rule

1. Count zero, one and multiple resolved quanta in 524,288 independent launches. The single rate is the fraction giving exactly one.
2. In 524,288 separate independent **pairs** of launches, preserve the spectral state when checking both numbers. Route two successful singles into opposite inputs of a balanced splitter. Score one for an opposite-output coincidence, zero for every other attempt, including failed pairs. Use .9 independently calibrated efficiency per output.
3. With combined absolute bias at most .001 in each rate, reject the model if **both** the first fraction exceeds .824 and the second falls below .10731. At a true single rate of .820 or higher the model requires a coincidence rate of at least .11131. Otherwise the first measurement alone has to fluctuate upward to trigger rejection. In either case the specified joint rule has false alarm probability at most $\exp[-2(524288)(.003)^2]<.000080$ by Hoeffding. No search over settings or multiplication of confidence levels is used.

Use independently randomized trigger histories, and check for shared jitter, common phase drift or a common random choice of wave shape. Two copies sharing the same hidden change can interfere perfectly despite being individually mixed. Verify a common calibration of the source for both stages. Characterize the spectral floor, absence of initial holes, thermal excitations, loss into other modes and false number heralds. Measure the splitter response across the band, dark and accidental events, coincidence window, detector saturation and recovery with independent probes. Loss of coincidences can falsely reject. Extra mismatch usually increases coincidences and can hide a violation. The .001 budget is a demanding assumption, not an achieved precision.

The [synthetic records](ratepurity-test.csv) include a fixed-grade source and a control prepared directly as a pure resolved single mixed with silence at the same rate. The primary rule accepts the first in that simulation and rejects the control. Its estimated design miss bound for the ideal control is below .0000025 with the specified biases. This is a failure test for the **source and measurement assumptions together**. Standard quantum mechanics gives the same two readings with the same preparation and instruments. An ordinary intensity wave has no corresponding single-number projection without a further readout law.

[Prior work and comparison](ratepurity-protocol.md) · [Proof](ratepurity-proof.md) · [Rational certificate table](ratepurity-certificate.csv) · [Independent state checks](ratepurity-check.csv) · [Plot data](ratepurity-data.csv) · [Replay](README.md#replay)

**Decision.** Use the finite bound when purity cannot be guaranteed. The table picture predicts a constraint without fitting the input orbital. The quantum energy ladder, exclusion and number measurement are still supplied. The next concern is whether an instrument with partial transmission near its cutoff retains such a test.
