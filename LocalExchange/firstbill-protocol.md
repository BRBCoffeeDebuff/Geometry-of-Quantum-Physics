# 90Z · Can a linear mean payment force a fixed amount at first response?

2 January 2027 UTC · [Source 97c1a50e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/97c1a50e34c28624756a0239a06b51dff14835f3) · [Plan](../RESEARCH_PLAN.md)

## Question

Remove [90Y](readybalance.md)'s unit cost per report. Send identical prefixes of increasing energy to a local receiver, closing the gate at an unannounced point. Let a single mark pay an unknown nonnegative amount at its first crossing. Do a linear mean payment curve, linear mark probability and one spare unit shared by two receivers determine individual deposits? If the answer is negative, try one extra calibration using a moment of the pre-existing reserve. Account for any imposed scale.

## Prior screen

* [Khrennikov, 2011 manuscript, §3 Eq. (24)](https://arxiv.org/pdf/1105.4269#page=9) sets the collected energy at the click through calibration. [The subsequent first-hitting discussion](https://arxiv.org/pdf/1301.0011#page=5) continues that program. [90L](hotlayer.md) distinguishes heat at first passage from actual uptake. The present comparison admits variable payouts and keeps each attempted gate.
* [90P](beforetheend.md) and [90Q](unannounced.md) examine earlier passive deposits and stored energy. [81R](runningmiddle.md) uses correlations between successive payments. [79S](conefill.md) assumes a specified minimum bill. [90W](missingstep.md) and [90X](hiddenreversal.md) constrain binary selection only. The question here is about a single gate. Conditional mean identification by integration, variance decomposition and convexity are standard tools. No priority claim. The searches of accessible manuscripts and indexes also covered calorimetry, shot noise, pulse integration and marked processes. They did not settle this combination.

## Comparison before testing

Model both physical arms as prefixes in their own fixed order, with fractions $x,1-x$ of one incident energy. Each starts with a nonnegative share of a unit reserve, independent of the late stop. Allow complementary uniform mark thresholds, correlated with the stores, and arbitrary single payouts limited by the energy already present. Assume no energy supplied after marking for that payout. Challenge with postponed payment, surplus energy and a binary allocation of the reserve. Compare with an ideal photon in uniformly weighted temporal modes sorted into two gates and a dump. Standard counting fixes the deposited energy through the source state.

Check ideal mean curves for both arms and optimize the spread independently with linear programs on finite threshold grids. Refine the grids and separately sample random continuous trials. Seed 90026. Absolute tolerance $10^{-8}$ on discrete identities. Hold out 31 bins and partially randomized preloads. Test whether at full exposure energy variance exceeds a calibrated .02 bound with 2000 independent preparations, one-sided risk .005 and .01 total upward allowance on the mean squared deviation. Explicitly state failure modes of the prefix identification.

## Search log

~~~text
site:arxiv.org classical model single photon detections random threshold integration energy detectors first passage time variable amplitude pulse Khrennikov energy threshold detection discreteness
integrate and fire first passage energy threshold resets photon counting classical stochastic detector pulse energy shot charge fluctuating amplitude quantization
site:arxiv.org pulse counting calibration electrical substitution stochastic energy transfer mark distribution first moment compound Poisson current shot noise Schottky Fano calorimeter
site:arxiv.org compensated marked point process martingale marks conditional distribution intensity first moment marks fixed deterministic conditional variance optional projection
calorimetric measurements single photon energies response mean nonlinear distribution variable photon energy detector transition edge sensor optical counting deposited energy
stopped process thresholds hitting times payout conditional on first passage accumulated energy distribution marked threshold variable payments constrained budget
~~~
