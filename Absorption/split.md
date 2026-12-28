# 30F · No finite clock wins, but a finite one comes very close

[Study index](README.md) · [Originality and test plan](split-protocol.md) · [Proof and certificate](split-proof.md)

A pulse fills a flat energy band. It arrives at one of two times, one reciprocal bandwidth apart. The receiver has a clock, a lamp for each arrival and somewhere to put every possible remainder of the incoming energy. It may stay silent. Each answer must be correct.

[Two clock levels suffice](span.md) when the initial clock spans up to half the pulse bandwidth. **Between half a bandwidth and one full bandwidth, including the upper endpoint, no finite list of clock energies gives the best possible answer rate.** Even a countable list with arbitrary weights falls short. Some initial weight must be distributed without individual point masses. This theorem does not determine whether that part has a smooth density.

## How big is the difference?

Take a span of three quarters of the bandwidth. Out of a million launches the illustrated three-level clock would identify about 560,660 without mistakes. A specific 257-level preparation gives about 582,199. Even unrestricted choice of the clock can add **fewer than 10 more correct reports per million on average** to that finite design.

| Quantity | Certified fraction per launch |
|---|---:|
| Attainable by the specified finite clock, at least | 0.582198930881 |
| Upper bound for any clock with this initial span | 0.582208200201 |
| Room for improvement, at most | 0.000009269320 |

![A finite approximation and the certified room left to improve it](split.png)

The left plot shows a large population at each end and many smaller contributions in the middle. The right plot keeps the same physical clock and refines the mathematical check between its levels. More checks tighten the guarantee. No experimental counts went into this figure.

## Why the exact optimum needs more

Imagine sliding a window across the clock's energy levels. Each level inside contributes an arrow. Their sum measures the overlap that prevents a definite time label. At an occupied interior energy with positive point mass a whole arrow enters the window in one jump.

Replace it by two half weights very close together. Across the narrow interval between them, the arrow sum now passes through a midpoint. If the neighboring sums point in different directions, the length at the midpoint is strictly less than the average of the lengths at its ends. That saves some unanswered trials. Where both half weights already fit, their tiny opposite phase changes largely cancel. A sufficiently small split wins. The proof checks both edges of the window, including an exception at a full bandwidth.

Making the split **too large** can make things worse. At span .51, replacing the middle of the three-level example by two levels .06375 to either side lowered its score from .50553 to .50292. The geometric argument is local.

## The proposed test failed

Testing exact optimality with finite precision would be misleading. A finite clock can approach the unrestricted score arbitrarily closely. Instead we [specified](split-protocol.md) a more modest comparison between at most two initially occupied energies and the three-level design at span .75. It requires at least 13,375 correct reports and zero wrong ones in 25,000 independent trials. The ideal quantum model separates these cases. A probability of just .00005 per trial of turning a correct report into a wrong one reduces design power to **28.65%**. The target was 95%.

**Withdraw this test at the planned calibration.** Even ignoring the required number of correct labels, a worst-case error probability above about 2.05 per million defeats that power guarantee. The [calculation](split-cost.csv) retains the original cutoff. A future test should allow some wrong reports, fix a new comparison before any data and count every launch.

The result describes what an optimally prepared reference can reveal under ordinary quantum mechanics. It depends on the flat spectral edges, exact delay, ideal energy matching and an unambiguous label rule. It gives no evidence that nature supplies a continuous clock, that light takes a shortest route or that a particular lamp must fire.
