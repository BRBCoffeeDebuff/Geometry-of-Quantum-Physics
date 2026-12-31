# 26E · What a short look at a photon can tell us

28 December 2026 UTC · [Research record and reproduction](README.md) · [Prior work, source revision and tests](local-protocol.md) · [Proof](local-proof.md)

**Follow-up in [26H](sensitivity.md).** The explicit half-spectrum counter below has infinite mean physical creation frequency. Its probability calculation remains valid in the local algebra. The follow-up bounds the sensitivity of smooth alternatives.

Suppose a switch lets a detector listen to a passing wave for only two ticks. In one trial the line carries a single photon whose characteristic time is one tick. In another it carries the vacuum. How often can the instrument recognize the photon if it must stay quiet in 9,999 out of 10,000 vacuum trials?

**For the particular pulse and one-way field below, the best hit rate lies between 5.7% and 9.9%.** This allows every binary measurement on the accessible field, even idealized ones that would be very difficult to build. A measurement of one specially shaped mode gives about 5.75%. The exact optimum at that false-alarm rate is open.

![Finite-window probability brackets and convergence for the pulse-time window](local.png)

The upper and lower marks are bounds on a probability. Their separation measures a gap in our knowledge. There are no experimental error bars here. The right panel includes false-alarm probabilities far too small to calibrate in an ordinary experiment.

## Why listening longer matters

A device that could collect a whole wave mode could tell zero photons from one with certainty. Cutting the wave off at two times changes the frequencies the device can distinguish. A combination of local wave components that is good at rejecting vacuum fluctuations can miss much of the photon. The short window forces a compromise. Ordinary vacuum looks noisy in the modes naturally adapted to that window.

Draw a circle with angle $2\arctan(t/\tau)$, where $\tau$ sets the duration of this particular pulse. The listening interval $(-R,R)$ occupies a fraction $2\arctan(R/\tau)/\pi$ of the circle. Call the remaining fraction $\alpha$. This fraction gives the exponent in the optimal detection law. Writing $d$ for a small allowed vacuum click probability, the [conditional theorem](local-proof.md) gives

$$
p_{\rm best}(d)\sim
\frac{\sin(\pi\alpha)}{\pi\alpha^\alpha(1-\alpha)^{1-\alpha}}\,
d^\alpha\log(1/d).
$$

At $R=\tau$, half the circle is missing. The leading estimate is then $(2/\pi)\sqrt d\log(1/d)$. At the chosen $d=0.0001$ it is 5.86%. This estimate alone cannot certify an upper limit. The worked bounds above use finite inequalities. For exact silence in vacuum, an established theorem already forces zero hits for any finite window.

| Window radius in pulse times | One local mode | Numerical upper bound | Leading estimate |
|---:|---:|---:|---:|
| 0.4142 | 0.300% | 0.954% | 0.364% |
| 1 | 5.753% | 9.808% | 5.863% |
| 2.4142 | 43.415% | 54.626% | 36.378% |

The last row shows why the finite bounds matter. Even the achievable rate exceeds the leading estimate. [Data for all 42 cases](local-data.csv). The limit holds for each fixed window. Very long observations at fixed $d$ are a different limit.

## The proposed reading

Prepare independent randomized gates with either the line in vacuum or a photon of positive-frequency amplitude $2\tau\sqrt{\omega}\exp(-\tau\omega)$, with the same clock and switch. Its mean angular frequency is $1/\tau$. It has tails on both sides of the interval. The number $R$ is a time in the traveling coordinate at a fixed observation point. A device may use the entire history of the current inside the gate, store it and give one binary result later. A private auxiliary system initially uncorrelated with the input is allowed. A source flag, an earlier absorbed piece of the pulse or later access to the line would change the experiment. Count every gate. A missed photon is a zero. The test asks only whether the binary output changes with preparation. It makes no identification of a fractional energy with a click.

* **Concrete ideal measurement.** Use the [two weighted current quadratures](local-proof.md#one-achievable-local-reading) of one local oscillator mode and project onto its nonempty levels. This stipulates a joint quantum interaction with the mode. Reading two numbers from separate homodyne shots cannot implement it. A physical implementation with limited bandwidth, a finite switch time and a stable record remains to be derived.
* **Ordinary comparators.** Perfect access to the full incident photon mode gives unit efficiency at zero dark probability. A noiseless classical pulse of known nonzero shape is also distinguishable from a zero field in this window. Vacuum fluctuations and the positive-energy condition matter. With one fixed field quadrature in vacuum rms units the photon density is $(1-b+b y^2)\varphi(y)$, where $b\le1$ is squared mode overlap and $\varphi$ is the standard normal density. This follows by resolving the photon into that mode and an orthogonal remainder. At fixed $d$, select the two tails $|y|\ge h$, where $2\Pr(Z\ge h)=d$ for standard normal $Z$. The likelihood ratio increases with $|y|$. The hit rate $d+2b h\varphi(h)$ is at most 0.1704% here, even permitting $b=1$. The same threshold in a classical Gaussian displacement model has the two ordinary shifted Gaussian tails, with displacement fixed by independent calibration. No comparison is universal over classical noise models.
* **Prospective failure rule.** At $R=\tau$ fix 40,986 independent gates of each type. Use one-sided exact binomial limits at 97.5% per arm with a verified absolute bias budget of $10^{-5}$ per probability. With zero vacuum clicks the corrected upper limit $1-0.025^{1/40986}+10^{-5}$ falls below $10^{-4}$. With at least 4,219 photon hits the corrected lower limit exceeds 10%, above the conservative 9.9% bound. Together these observations reject the specified model at family error at most 5%. Other windows are exploratory. This is a precision calculation, with no guarantee of power near the boundary. [Gate calculation](local-gates.csv).
* **Calibration hurdle.** Out-of-window coupling is especially dangerous. Inject calibrated early and late probes, characterize the gate impulse response, bound coupling paths and memory independently, and isolate preparation labels. Classical probe checks alone cannot certify absence of all other quantum couplings. Bound mode mismatch, jitter, photon-number impurity, dark events, recovery and drift on independent runs. A bound on the input trace distance bounds changes of any effect probability. Uncorrelated loss can be included in the device. For pure loss before detection the ideal hit rate becomes $\eta p+(1-\eta)d_{\rm actual}$. If misses or missing records are ambiguous, take the worst case for rejection. No such calibration is established here. Optical carriers many cycles long have a different spectrum.

## What changed

The earlier [energy-loading optimum](photon.md) concerns the mean excess energy of a specific circuit. The present question asks which preparation can be identified using any permitted local reading. Neither number predicts the other. [Falcone and Conti](https://arxiv.org/pdf/2509.11599) already bound local detection by approximation from the commuting region. [Lashkari](https://arxiv.org/pdf/1810.09306) already evaluated conformal moments for the current excitation. The comparison for review is the matching one-copy limit including its coefficient and a local witness. Its originality is unresolved.

**Simplicity audit.** The circle gives a short description of a hard trade-off. The proof uses the conventional free current, its vacuum, a prepared one-particle excitation, local observables and the quantum probability rule. The frequency change of coordinate introduces no adjustable parameter. After choosing the pulse family the ratios $R/\tau$ and $d$ determine the comparison. It adds no prediction beyond the same quantum field theory. The circle labels possible arrival times on one light ray. It supplies neither a minimum path taken by light nor a physical extra direction. The unit of action, why one record occurs, and how a detector acquires and retains that record are still inputs or open questions.

**Next physical question.** Can a detector built from a small number of time-limited couplings and a readout actually attain this kind of scaling? An abstract local effect and an economical mechanism can be very different. Keep the timing, energy cost, cutoff and vacuum comparison visible.
