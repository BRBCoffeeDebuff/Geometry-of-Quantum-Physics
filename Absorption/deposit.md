# 30A · Which detector rang, and by how much?

[Study index](README.md) · [Literature and comparison fixed in advance](deposit-protocol.md) · [Proof](deposit-proof.md)

Imagine a pulse with two colors. Wait half a beat and the colors change from adding to subtracting at a chosen reference phase. Can a receiver read that difference by absorbing the pulse? If it can, does the timing also tell us how much energy one detector must gain?

**A clock can settle the difference in energy either way.** Give the two colors energies 5 and 6 and let the clock occupy four equally spaced levels, 0 through 3, with equal coherent amplitudes. On three launches out of four, on average, we can identify the sign without any wrong reports. We get precisely those same statistics with either of two receivers. Every accepted event raises its detector by 5 in the first receiver and by 6 in the second.

| Energy in units of the color gap | Gain 5 | Gain 6 |
|---|---:|---:|
| Incoming mean | 5.5 | 5.5 |
| Mean deposited over **all** launches | 3.75 | 4.5 |
| Mean left in the signal | 1.375 | 1.375 |
| Mean clock change | +0.375 | −0.375 |

![Scores versus the chosen energy and energy accounting in two implementations](deposit.png)

The left panel joins allowed integer settings to guide the eye. Between them this four-level device cannot absorb into either prescribed meter. Add empty clock levels halfway between occupied ones and gain 5.5 becomes possible too. The clock then changes state on every accepted event, even though its *mean energy change is zero*. In this example its new state is orthogonal to its initial state. Checking the mean would miss the entire change.

## Why the clock matters

Total energy 7 can mean color 5 with clock 2, or color 6 with clock 1. Those alternatives can interfere. At total 5 or 9 there is only one possibility, so it says nothing about the sign. Three paired totals survive, all equally probable. Once the sign has been read at total 7 the detector can take 5 and leave 2, or take 6 and leave 1. Neither option spoils the comparison. Requiring the same pure clock back exactly on every acceptance would destroy the advantage for **any** finite spectrum in this model.

This is a phase comparison, like reading a hologram with a reference beam. No measurement of distance travelled enters. A time shift $\pi\hbar/\Delta$ implements the sign flip under the assumed frequency to energy conversion. A two-color sign does not determine absolute emission time. The two equal-energy output ports, the quantum of excitation, the meter gap, the reference state and the probability law were supplied. No common action scale has been derived.

## A test an instrument could perform

Use a loss-accounted single-excitation frequency pair with $E=5\Delta$, independently randomized sign and a fresh reference. Resolve both receivers, the change $Q=8\Delta$ and the outgoing vacuum together. Preserve every launch. Record correct, wrong, blank, coincidence, residual energy and invalid trials. The ideal two-report subspace forbids coincidences. In the proposed score only a correct exclusive report **with both energy checks** counts one. A clock spanning at most three gaps gives at most 65.45% correct. Four gaps permit 81.17% with the specified sine preparation in the [proof](deposit-proof.md). This is the prediction of ordinary conserving quantum mechanics. A driven analyzer can reach 100% if its energy supply is left out. Classical linear interference reproduces the amplitude calculation and requires an additional rule for discrete counts.

Independently characterize levels and couplings, reference coherence and sign fidelity, input number contamination, timing windows, residual-mode coverage, calorimeter response, missed reports, recovery time and accidental records with known energy inputs, blanks and delayed trials. The main hazard is an extra energy store, including a drive, a switching transient or a reference carried by the source. A bound on mean energy alone cannot certify a spectral interval. If the joint spurious-score and preparation allowance exceeds .003 or the interval cannot be certified, withdraw the specified comparison.

For one preselected independent test, **107 or more joint successes in 142 launches** rejects the three-gap model at size at most .00882 including that allowance. Power at the adverse four-gap design is .9590. See [exact tails and 50,000 binomial repetitions](deposit-cost.csv). No other plot point is a confirmatory test. First audit the apparatus and isolation after any rejection. There is no proposed violation of quantum mechanics here.

**Decision.** The time comparison constrains the allowed deposits. It fails to select their common value. Next ask what happens over a succession of pulses with no fresh clock.
