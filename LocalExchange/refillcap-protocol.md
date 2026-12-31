# 67I · What meter range covers a mark and the refill it can hide?

31 December 2026 UTC · [Source 594d47a3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/594d47a3eb1c13ca8b0c4aed4e4ba794b08e56bd) · [Plan](../RESEARCH_PLAN.md)

## A repair after a failed test

Keep the [failed 67H comparison](equalfeed.md) intact. Give the incoming waves arbitrary nonnegative energy, and allow one direct payment per gate with capacity $K$ and disposal. Find necessary and sufficient caps on the bright and dark **energy** channels for a universal upper bound on the common input bill. Fix coefficients .55, 5.5 as in [67G](bothlight.md), and compare the meter caps with a maximum simultaneous payment and refill. Separate the range of a meter from its calibrated response.

* [Tan, Krivitsky and Englert, Eqs. (3)–(5)](https://arxiv.org/pdf/1210.8022#page=3), [J. Mod. Opt.](https://doi.org/10.1080/09500340.2015.1076080), describe loss and finite number resolution. The upper bin collects all sufficiently large registered numbers. [Tiedau et al., abstract and Fig. 1](https://arxiv.org/pdf/1805.05881), [Opt. Express](https://doi.org/10.1364/OE.27.000001), address a wide operating range using a loop detector. These are not uniform lower bounds on the mean readout for all classical pulses and apparatus histories. We assume such a bound separately.
* Use the [67H storage and truncation literature](equalfeed-protocol.md) and the [67E finite-energy screen](tiltbudget-protocol.md). Discarding overflow and the weighted square inequality are prior methods. The target here is a sharp hardware criterion for this specific inequality at all record lengths. Searches covered later detector tomography, energy-harvesting timing conventions and meter saturation. No priority inference.

## Fixed test and controls

Replay the [failed waveform](equalfeed-failure.csv) with the old caps $(2,1)$ and candidate $(3,1)$. Scan real-valued caps just under, at and above each analytic boundary using explicit funded histories. Include $K=0,.5,1$ and held-out $.75,1.25$. Test direct simple budgets against complex linear mixer propagation, time sequences with brightness jumps and a numerical minimization of clipped price at fixed required arm energy, tolerance $10^{-7}$. Check a switch leak and an uncalibrated response. A nominal energy range alone is not a lower response bound.

Use the [same primary settings as 67H](equalfeed-protocol.md) except **three** as the maximum registered bright count. Dark output cap one. Keep averages corrected by .95, the assumed lower response on true clipped energies. Check the four reported bright bins by direct enumeration and independently generated counts. Compare to the analytic repeat count on all-direct blocks. Keep all branches. Use fresh seed 67009, 1,500,000 independent 16-gate blocks, $K=.5$, reject above .035 with .009 adverse score bias. This is a new simulation after a failed earlier design. Check .95 contrast and doubled capacity separately, with no change of test to fit the outcomes.

## Search log

~~~text
site:arxiv.org finite battery "clipping" excess arrivals energy harvesting optimal discard capacity maximum expenditure input slot overflow causality
"battery" "energy overflow" "energy harvesting" arrivals clipped battery capacity finite before transmission slot energy can use immediately maximum consumption
site:arxiv.org "saturation" finite response photon-number resolving optical detectors calibration restricted dynamic range number quantum tomography high photon numbers 2026
site:arxiv.org energy bounded measurements photon number threshold finite cutoff optical detection lower bound expectation signal click saturation photon calorimeter
site:arxiv.org convex duality clipping energy reservoirs capacity loss common energy optimal storage discharge power rated battery saturated sensor verification
"Measuring Quantum Correlations using Lossy Photon-Number-Resolving Detectors with Saturation" optical calibration clipping 2026
site:arxiv.org photon-number resolving detector saturation calibration quantum detector tomography limit incident number microwave optical 2025 2026
~~~
