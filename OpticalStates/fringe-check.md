# 38V · A two-brightness optical test

[Reader](fringe.md) · [Moment proof](fringe-proof.md) · [Frozen design](fringe-protocol.md) · [Raw score moments](fringe-camera.csv)

## What the instrument measures

Use [the 38U exchange](debit-proof.md) with $K=9$, 81 segments, $g=9^{-4}$, each area $\pi/6$. Prepare one circular mode in a coherent state of amplitude $\sqrt x$, $x=1,6$ in photon units. A separate phase-locked reference mode $b$ has amplitude $\sqrt R e^{i\eta}$, $R=4$. Interfere the remaining light $a$ with the reference at a balanced splitter. Record both photon numbers $N_+,N_-$ and the signed momentum of the ring every time. These are number-resolving measurements. A pair of threshold counters is insufficient. Sort the shots by the preset reference phase, never by success.

For ideal mode matching, the difference operator is $D=a^\dagger b+b^\dagger a$. Score
$$
Y=\frac{N_+-N_-}{2\sqrt{xR}}
$$
when the ring has momentum one and the total count is at most 50. Score zero otherwise. This cap is a statistical rule. It does not discard launches. Keep flags for missing information separately. With no cap the mean is $\mathrm{Re}(e^{-i\eta}F(x))$. Estimate each component from half the difference of the sample means at opposite phases, using $(0,\pi)$ and $(\pi/2,3\pi/2)$. This removes a constant additive offset. A common phase shift leaves the signed area invariant.

The [full calculation](fringe-data.csv) gives $W=0.08197194227$ versus zero for any real nonnegative one-step filter with unknown fixed free delay, including identical hit rates. The corresponding resonant pair gives 0.08197538. [Controls](fringe-controls.csv) show that an added common increment of 0.71 radians changes neither the area nor the angle gap. Recording just success and mean intensity is blind to all phase changes of the scalar coefficients. A relative reference drift of 0.1883904 radians can produce the *same area* on the matched real filter. Independent brightness-dependent phase must be bounded.

## Sufficient precision and launch count

These bounds assume the single-step quantum model, independently generated probes, lossless calibrated reference mixing and independent trials. They do not describe arbitrary count noise.

**Overflow.** The mixer conserves total number. On a success exactly one excitation was removed. The joint tail for total count $r$ and success is therefore bounded by the incident independent Poisson sum at $r+1$. With $\mu=x+R$, a conservative upper bound on the resulting absolute component bias is
$$
\mu\Pr\{\mathrm{Poisson}(\mu)\ge50\}/(2\sqrt{xR}).
$$
It is below $1.9\times10^{-19}$ on both primary settings. An unmonitored dark-count tail or extra light entering the mixer invalidates this estimate.

**Noise.** Put $L=\mathrm{Tr}(a^\dagger a\rho_x)\le x$, $H=\mathrm{Tr}\rho_x\le1$. For uncapped successful shots, including their probability in the moment,
$$
\mathbb E[D^2\,\mathbf1_{\rm step}]
=(2R+1)L+RH+2R\,\mathrm{Re}\left(e^{-2i\eta}\mathrm{Tr}(a^2\rho_x)\right).
$$
The magnitude of the last field moment is at most $\sqrt{L(L+H)}\le L+H/2$ by Cauchy–Schwarz. Setting the score to zero on overflow can only reduce its second moment. Hence $|Y|\le B=50/(2\sqrt{xR})$ and $\mathrm{Var}(Y)\le v=1+1/(4R)+1/(2x)$.

**Decision.** Use the [preselected midpoint](fringe-test.csv) 0.04098597113. If the measured area is higher, challenge the zero-area response. If lower, challenge the specified exchange prediction. The two predictions need not exhaust possible devices. Interpret results on both sides with an allowance for missing or unresolved shots. If extremal assignments disagree, report an inconclusive test.

With $N_x$ launches per phase, each real component averages $2N_x$ independent signed scores with centered magnitude bounded by $2B$. Bernstein gives a two-sided probability at most
$$
2\exp[-N_x t^2/(v+2Bt/3)]
$$
for a deviation larger than $t$. Require total adverse systematic bias at most 0.002 per component plus the stated overflow allowance. If each complex error is at most $e=\sqrt2(t+0.002+\mathrm{overflow})$, then $|\Delta W|\le2e+e^2$ because both exact field magnitudes are at most one. Allocate 99% of the half separation to this bound. This gives $t=0.01220317695$ rounded down and
$$
N_x=\left\lceil\log(800)(v+2Bt/3)/t^2\right\rceil .
$$
The result is 74,703 launches per reference phase at mean one and 53,298 at mean six. All eight batches total **512,004** launches. The union bound over the four real components is at most 0.01. This is a sufficient design, with no optimality claim. The earlier [special superposition test](debit-phase.md) required 73,784 launches under different assumptions and tighter control of the prepared state. The five held-out brightnesses and synthetic controls carry no additional rejection claims.

Calibrate the phase per intensity with a bypass arm, the two mode amplitudes with independent power and vacuum references, the splitter and counter responses with known inputs, and rotor discrimination on prepared momentum states. Interleave brightnesses and reference phases. Include mode mismatch, stray light, pulse timing, count saturation, dark events, recovery, source drift and common correlations. For example, constrain reference errors to 0.0005 radians per setting, preparation and scale bias to 0.0005 in each component, and joint readout and control bias to 0.001. Recheck the second-moment bound including instrument noise before using the launch count. Keep a loss and overflow log. If calibration bounds fail, neither rate nor inference is certified. No laboratory data exist here.

## Numerical reproduction

Use [the listed environment](README.md#replay) in the repository root.

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B OpticalStates/fringe.py
python3 -B OpticalStates/fringe_plot.py
~~~

[Solver](fringe.py) and [figure](fringe_plot.py) are deterministic with no random sampling. The [rotor amplitudes](fringe-response.csv) come from [38U](debit.py) with refined eigenfrequencies, 32 negative momenta, all positive momenta through the input number and input numbers through 65. This actuator calculation has an independent product-space and time check in [38U](debit-check.md). The new optical calculation propagates both modes by exponentiating the real antisymmetric balanced-mixer generator separately in every total-number sector. It sums squared amplitudes at both exits. It uses neither the moment formula nor an expected phase to drive the mixer.

[Separate refinements](fringe-grid.csv) across all seven brightnesses give a maximum complex-field change below $3.7\times10^{-14}$ on reducing the negative cutoff from 32 to 8. At input cutoff 16 the change reaches 0.0474 rounded. At 40 it is below $7\times10^{-13}$. The omitted Poisson tail also bounds the field error analytically. The independent optical propagation changes the mean by up to 0.04644 at total cutoff 20. At 50 it agrees with the sum to $1.2\times10^{-14}$. The hidden-state and finite-illumination [counterexamples](fringe-hidden.csv) use a separate direct amplitude contraction. The sampled brightnesses are settings, not trials.
