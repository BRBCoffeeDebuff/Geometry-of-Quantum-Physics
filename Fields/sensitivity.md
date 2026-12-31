# 26H · Can a quiet mode still see the photon?

28 December 2026 UTC · [Research record](README.md) · [Screen and test criteria](sensitivity-protocol.md) · [Mathematical proof](sensitivity-proof.md)

**The concrete ideal counter in [26E](local.md) needs infinite mean physical frequency.** Its probability calculation survives. The proposed mode uses only one sign of frequency in a stretched time coordinate. Restoring physical time compresses the ends of that coordinate so strongly that the proposed pulse becomes too expensive. This happens even at a fixed small false-alarm probability.

Allow a smooth waveform containing both signs in that coordinate and the situation changes. A detector that collects a properly shaped oscillator mode can get close to the ideal rate with a calculable frequency budget. Both signs refer to a way of analyzing the gate. The incoming photon always has positive physical frequency.

![The limiting fraction of ideal sensitivity and finite-noise results for ten example profiles](sensitivity.png)

## First look at an ordinary finite number

Suppose the listening window extends one characteristic pulse time to either side of the photon's center, and allow one false alarm in 10,000 vacuum trials. Keep the [same incoming wave](local.md) throughout. One shaped input gives about **532 hits per 10,000 photon trials** at that vacuum budget. A single Gaussian example gives about 421 hits, using slightly more frequency. These results follow from the full finite equations. The exact optimum at that budget remains unknown.

The five components below are summed coherently into **one** oscillator. Each is a Gaussian times a rotating phase in the stretched coordinate $s=\log[(R+t)/(R-t)]$. Write $g(s)=e^{-(0.55s)^2/2}\sum_j w_j e^{-ic_js}$. Values are rounded here. Use the [full coefficients](sensitivity-carriers.csv) for reproduction.

| Component frequency $c_j$ | Weight $w_j$ for mix0 |
|---:|---:|
| 1.0 | −0.130866 |
| 1.5 | 0.690574 |
| 2.0 | 1 |
| 2.5 | −0.203989 |
| 3.0 | 0.268157 |

Balance this complex waveform with a small conjugate correction as in [26G §4](quiet-proof.md#4-can-a-genuine-interval-mode-attain-both-terms). Choose the real and imaginary parts as the input quadratures with canonical scaling. Count a hit if the resulting mode has any excitation. The computed vacuum probability is 0.000099999 and the hit probability is 0.05321768. The [table](sensitivity-profiles.csv) records three five-component searches and seven single Gaussians. This construction was found during the numerical exploration. It is no claim of a globally optimal pulse.

## Why the frequency requirement changes

A wave that is cheap to extract favors the middle of the gate. A mode that best matches the photon under an extremely low false-alarm requirement also needs information from near the edges. The part it would like to use decays just slowly enough to give an infinite cost in physical time. One can reduce its weight near both ends. The [derivation](sensitivity-proof.md) gives an optimal rule for that reduction, with a corresponding phase fixed by analyticity.

To compare windows and budgets, write $d$ for the allowed vacuum probability, $R$ for the half-duration and $\bar\omega_{\max}$ for the maximum mean angular frequency of the mode's normalized creation excitation. Define
$$
L=\frac{2\pi R\bar\omega_{\max}}{\log(1/d)} .
$$
[26G](quiet.md) shows that even a mode selected purely for low noise requires slightly more than $L=2$ at small $d$. For the half-window example, the exact limiting comparison is

| Allowed $L$ | Fraction of the 26E ideal hit rate retained as $d\to0$ |
|---:|---:|
| 2.5 | 86.389% |
| 3 | 95.674% |
| 4 | 99.335% |
| 6 | 99.975% |

**99.335% is a ratio of two vanishing probabilities.** It would be wrong to say that the detector sees 99.335% of the photons. It would also be wrong to substitute this limiting ratio into the finite example above. No finite fixed multiplier captures the entire leading rate. Approaching a specified fraction below one requires only a finite multiplier. For example, doubling the leading minimum frequency budget almost suffices for the full rate. [Other windows and independent optimization](sensitivity-limits.csv).

The finite five-component profile uses at most 3.9999 in the same units up to numerical precision. This uses a conservative combined cost that also counts the opposite-frequency tail. The single Gaussian of width parameter 0.75 has positive-frequency cost about 4.04486 and combined cost 4.04492. It misses the cap of 4. I kept it as a simpler comparison at a slightly larger cap. The waveforms with fewer components or a sharply cut spectrum illustrate the risks of assuming that every quiet pulse is also efficient or cheap.

## What would an experiment measure?

The simplest proposed comparison uses the single Gaussian (row single4, allowing $L=4.05$) and the [fixed polynomial mode with its optimized decision](fixed.md). Use the same independently characterized source, randomized photon and vacuum preparations, interval and clock. Choose the full binary measurement appropriate to each mode and keep every launch. With ideal mode selection the predictions are a vacuum probability of 0.0001 for each, with photon probabilities 0.042097 and 0.001827 respectively. This compares the **whole choices of input and readout**. It cannot isolate one component of the apparatus as the cause.

An illustrative precision design takes five million independent gates for each of the four rates. At the expected counts, two-sided exact binomial intervals with error $0.05/4$ each plus absolute bias $10^{-5}$ per rate give radii of about 0.000022 for the vacuum rates and at most 0.000235 for the photon rates. [Gate calculations](sensitivity-gates.csv). Reject the calibrated four-rate prediction if any predicted rate lies outside its enlarged interval. Use worst-case treatment of missing records. The five-component design is exploratory. A new confirmatory comparison would need its own error allocation.

The source purity, gate leakage, access to the selected mode, calibration of relative phases, frequency tails, detector efficiency, resolution of the number basis, recovery and dark background all need independent checks. Ordinary pure loss in the incident line replaces the photon probability by a mixture with the vacuum probability. A threshold device coupled to all incoming light does not perform either of the specified measurements. We have no certification of a hardware implementation or of errors this small.

## Assessment

The cleanest result is a change in the **physical interpretation** of the earlier mathematics. A well-defined local measurement can have an infinite cost under a specific resource measure. Nearly the same response may still be attainable at finite cost. The proof sharpens the distinction between an ideal observable and a proposed detector. The frequency resource still differs from switching work.

The [closest prior interpolation results](sensitivity-protocol.md) give established mathematics for analytic functions. Our use of them to compare detectors, including the physical limiting argument, is for review. The free field, its vacuum, the specified photon, the quantum probability law and a number projection remain assumptions. No observation departs from conventional quantum theory. The geometric coordinate helps organize the calculation. It has not explained how light picks a path or why a detector leaves exactly one permanent record.

**Next question.** Can a time-ordered interaction with an auxiliary oscillator actually transfer the required pair of wave components without access outside the gate? Include added noise, extraction efficiency, the work of the controls and the readout assumptions.
