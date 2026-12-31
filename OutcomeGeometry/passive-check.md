# 35Z · A finite cancellation and an expensive limit

[Physical picture](passive.md) · [Derivation](passive-proof.md) · [Frozen comparison and prior work](passive-protocol.md) · [Replay](README.md#replay)

## Direct checks

[The simulation](passive.py) creates normalized occupation amplitudes one incident excitation at a time using the specified real mixer. It sums over the incident coherent occupation $m$ and the required outgoing occupation $m+n$ before squaring, with $n$ the incident signal number and equal level $k$ on both reference ports. The nominal and rotated projections are **joint events**, including the vacuum output. A second calculation evaluates the Laguerre polynomial and its derivatives. The first never calls that formula to set a transition. Dephasing the coherent number alternatives by averaging their probabilities is a deliberately broken control. Full bunching is also checked by propagating all paths in separate complex Fourier mixers and checking normalization.

* [Direct comparison](passive-data.csv) at $k=1,2,3,5$ and [cutoff](passive-cutoff.csv). For the held-out fifth level the largest error at cutoff 32 is below $10^{-16}$ in these probabilities. The two-term cutoff gives errors as large as .0422 at the first level. Absolute target $10^{-9}$. [Phase scan](passive-phase.csv) samples the exact finite-cutoff wave sums, with no statistical claims about the grid. The phase-randomized control gives 1.580% on vacuum for $k=2$, independent of the chosen shift.
* [Bunching](passive-fusion.csv). Five reference singles entering five different inputs reach a specified Fourier port together with probability .0384. In the reverse test using five of the second-level interference devices, the probability for exactly five signal units includes a factor $.040761^5$ as well. These factors precede any cost of purifying the references.
* [Negative event](passive-signed.csv). Use the [single admissible-looking curve from 35Y](receiver-proof.md#the-alternative-geometric-condition) with signed weights $(0,2/3,-1/3,2/3)$. Give two identical interference tests half each of power fraction $\eta$ and require the rest to match vacuum. Write $b_1=.04076106$, $b_2=.00596932$ for the calibrated second-level test. Given two signal units the joint rate is $D_2=2(\eta/2)^2 b_1^2$. Given three it is $D_3=6(\eta/2)^3 b_1 b_2$. The curve predicts $(-D_2+2D_3)/3$, already **−.00015525** at full transmission. It is a mathematical inconsistency. No negative frequencies could be measured. At zero transmission the signal disappears and division by $D_2$ is undefined.

## What finite filtering buys

If the initial dark row starts at index $k$ with coefficient $r_k>0$, after dividing out $r_k\tau^k$ the error vector is perpendicular to $E_k$ and has norm at most $\tau/r_k$. For $m$ independent filtered slots the distance of the tensor from its ideal version is at most
$$
 \sqrt{(1+\tau^2/r_k^2)^m-1}.
$$
For a comparison with slots on both sides use this bound on each side, then Cauchy–Schwarz and the triangle inequality. For example if both sides have errors at most $d$, the probability after rescaling has absolute error at most $2d+d^2$ when the remaining input and output vectors have norm one. Subsequent rescalings amplify this error. There is no uniform useful rate if $r_k$ is unknown or very small.

For the second step with ideal extracted references, let $b_0=0$ and $b_l$ be the interference device probabilities in [Eq. 3](passive-proof.md#a-simple-zero-removes-the-linear-response-hypothesis). The rescaled error norm per device after filtering at power $\sigma$ is at most $\sigma\sqrt{\sum_{l>1}b_l^2}/b_1$. For $n$ parallel devices substitute this bound for $\tau/r_k$ above. In (2) the rate for the target component has prefactor $n!(b_1\sigma)^n/n^n$. An absolute measurement error $\delta$ in that joint rate becomes $\delta$ divided by the prefactor before the tensor error bound is added. The cost rises rapidly even in a perfect model.

[Loss of rate](passive-leak.csv) is a different, physical noise example. Choose input and output levels independently, each 80% at two and 20% at three. Count the two filter successes in the rate. At power transmission .01 the rescaled vacuum response falls from .00344 to .000034, but the raw one-unit response is only $2.61\times10^{-10}$. This deliberately noisy mixture is outside the sharp hypotheses. A nonzero background *below* the intended level grows relative to it under the same filter. Postselection cannot repair dark counts.

## Proposed experiment with already calibrated optical levels

Use equal-frequency, indistinguishable, independently prepared two-photon and coherent reference inputs, with the signal port in vacuum. Set $\rho=2-\sqrt2$ and reference mean occupations $2\rho$ on input and $\rho$ in the output match. Use the matrix in the [proof](passive-proof.md). Resolve two photons on the first output, displace the second by the negative of the test amplitude and check vacuum, and check that the third is empty. Record all three outcomes on every gate. Hold the power fixed and randomize which of two test phases separated by $\pi$ is used. A joint success is exactly the specified triple. Missed registrations are part of the raw record.

The prediction using calibrated quantum sources and ideal readout goes from zero to .01834254. A phase-erased mixture gives equal rates. For the specified two laws the individual midpoint is .00917127. Use as a **single** rejection statistic the sign-flipped rate minus nominal, with threshold .00917127, halfway between equal rates and the predicted difference. If the statistic exceeds threshold reject the equal-rate comparison, otherwise reject the specified ideal contrast as a binary choice. A third model can fit neither. Allow independent trials and at most .0005 absolute adverse bias per setting. For $L$ launches per setting the one-sided risk under either prediction is bounded by
$$
 \exp[-L(.01834254/2-.001)^2]
$$
using unrounded values. [68,971 per setting](passive-test.csv) suffice for .01. No scan chooses the phases or supplies additional independent tests.

Verify source contamination including missing preparations, mode overlap, pulse and reference phase drift, transfer matrix and detector efficiency with separate calibration runs. Include dark responses, saturation, coincidence windows, missed counts and recovery with blank and spaced test pulses. Unresolved numbers and unheralded loss can dominate the assumed bias. Recompute the prediction intervals and power with the measured response model before using the design. This setup checks cancellation in a known optical circuit. An intensity-only incoherent model fails to show the contrast, while conventional coherent quantum optics predicts it. The test neither demonstrates the availability of ideal abstract labels nor proves the infinite family of inequalities. No experimental observations are reported.
