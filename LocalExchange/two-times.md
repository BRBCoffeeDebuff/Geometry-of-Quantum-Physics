# 62G · Two measurements at different times can test one source

[Index](README.md) · [Prior work and test design](two-times-protocol.md) · [Program](two-times.py) · [Data](two-times-data.csv) · [Controls](two-times-tests.csv) · [Random tests](two-times-random.csv) · [Tails](two-times-tails.csv) · [Replay](README.md#replay)

Two groups of launches can test the same source without directly measuring its coupling strength. Stop the first group early and count how often the pulse has left. Stop the second group later and count how often the released pulse is in a specified high-energy band. The first reading limits how much the source can do. The second tells us how much it had to do.

For the timing and bandwidth specified below, **9% early departure and 30% late departure are possible together**. They become incompatible if all 30% arrived in the high band. The distinction survives the proposed error allowances.

![The late high-energy count requires a minimum early departure probability. A small unrecognized spectral population can invalidate the inference.](two-times.png)

There are no intermediate measurements on the later launches. Observing the same wave twice would be a different experiment. These are predictions of ordinary fixed-generator evolution with separately calibrated measurements.

## Combine two observations of the same contact

Use [62F's source and receiver](spectrum.md). Assume a fixed Hamiltonian and one initial pure direction. The spectral probability distribution of the **full Hamiltonian in that direction** has support of width at most $W$. The width is an independent calibration. An energy scale inferred from the two rates themselves would be circular. Let $D_\tau$ be the departure probability at time $\tau>0$ and $s=W\tau/(2\hbar)$, $0<s<\pi$.

At the later time $T$ let $c^2$ denote survival and $\mu,\nu$ the two unconditional moments of the receiving Hamiltonian relative to the starting mean. Define $L$ by the right side of the [62F bound](spectrum.md#a-sharp-bound-for-one-initial-direction), with its stated endpoint conventions. Then
$$
L\ \le\ K^2\ \le\ \frac{W^2 D_\tau}{4\sin^2 s}.
$$
Indeed the squared source coupling $K^2$ equals the variance of the full energy $X$ in the initial state. For an independent copy $X'$,
$$
D_\tau=2\mathbb E\sin^2((X-X')\tau/(2\hbar))
\ge 4 K^2\sin^2 s/W^2.
$$
This is the [61Z chord argument](half-turn.md#the-exact-ambiguity-from-visibility-alone) applied directly to survival. Above half a turn across the band, its second estimate can improve the upper endpoint to $W^2(1+\sqrt{1-D_\tau})/[4(1-\cos s)]$ when $\sqrt{1-D_\tau}<-\cos s$. For a receiver with known individual energies, use the directly measured moments and propagate their joint uncertainties. These are necessary inequalities, not a complete characterization of joint readings for fixed times.

### A binary high-band test

Suppose the compressed receiver energies are nonnegative and let $b$ be the late probability per launch of reaching an offset at least $\Delta>0$. Total departure is at least $b$. Substitute $\mu\ge b\Delta,\nu\ge b\Delta^2,c\le\sqrt{1-b}$ in the increasing lower bound to obtain
$$
\boxed{D_\tau\ge\sin^2 s\,(\Delta/W)^2\,\frac{b}{1-b}.}
$$
A separate total-departure reading can tighten this further. The assumption on low energies allows the indicated substitution. Signed offsets can cancel. As always the final spectrum includes the internal receiver interactions.

**Sharp coefficient.** In units $W=\hbar=1$ take the two coordinates receiver and source, diagonal entries $0.8,0$, coupling $0.3$. The eigenvalue gap is exactly one. The high-band and total departure probabilities are both $0.36\sin^2(t/2)$. At $T=\pi$ or $5\pi$ the binary bound is attained for every allowed earlier time. Replacing 0.8 by any $0<\Delta<1$ and the coupling by $\sqrt{1-\Delta^2}/2$ gives the corresponding family. With positive early departure, equality in the chord step requires all independent differences to be zero or of magnitude $W$ since the sine ratio decreases strictly. Thus only a two-point occupied full spectrum at the full width can realize equality. A three-level system can have excess even if the later moment bound is tight.

## Prospective comparison

Choose $\tau=\pi\hbar/(2W)$ and $T=21\pi\hbar/(4W)$, with $\Delta=0.8W$. Use 100,000 independent launches per time, randomly interleaved. Per launch identify early departure, or late departure and high-band membership. Count source returns and missing outcomes. Allow absolute systematic error 0.002 and sampling radius 0.008 per rate. Include loss, background, state drift and energy misclassification. The three marginal sampling intervals miss with combined probability at most $6e^{-12.8}<0.000017$. Verify time, band and width on separate data. Take the least right side over their calibrated ranges and include any confidence failures. In the numerical example the ratios are treated as given.

Reject the joint model only when the early upper rate falls strictly below the required rate at the late lower endpoint. At the hypothetical rates 0.09 and 0.30, the early upper value is 0.10. Late high-band probability at least 0.29 requires at least 0.13070 early departure. This is a falsifiable comparison. It would challenge the common static source, bandwidth and readout assumptions taken together.

[Two simple checks](two-times-tests.csv) explain what the test buys. In a two-mode model of gap $\Omega$ and offset $\delta$, departure is $(1-\delta^2/\Omega^2)\sin^2(\Omega t/2)$ in scaled units. Two such models match both total rates exactly with offsets about 0.257 and 0.493. Neither reaches the chosen band. If $\delta\ge0.8$, $\Omega\le1$, the early sine squared is at least $\sin^2(0.2\pi)$. A total late rate of at least 0.29 then requires early departure at least 0.10019 already for a single detuned pair. The full bound has a wider margin and allows arbitrary receivers satisfying the hypotheses. A resonant pair and one fixed at offset 0.8 also match the early rate alone while differing in their later rates.

### A missing tail can invalidate the test

If an independent certificate bounds
$$
R_W=\tfrac12\mathbb E[(X-X')^2\mathbf1_{\{|X-X'|>W\}}],
$$
then $K^2\le W^2 D_\tau/(4\sin^2 s)+R_W$ by applying the chord argument on the remaining differences. Add this correction before rejecting. A probability allowance for rare high frequencies gives no such variance certificate by itself.

For odd $n$ take a full spectral gap $4nW$ and initial upper mass $\epsilon=0.05/n$. The relative phase at the early time is $2\pi n$, so the wave returns perfectly. At the late time it is $21\pi n$, giving departure $4\epsilon(1-\epsilon)$, entirely in the high band since the receiver offset is $4nW(1-2\epsilon)$. The squared coupling $16n^2W^2\epsilon(1-\epsilon)$ grows without bound. These devices violate the proposed width cap. The [tail examples](two-times-tails.csv) illustrate why early survival alone cannot establish it.

[Program](two-times.py) compares exponentiation with independent spectral sums and verifies the corrected bound in [750 random cases](two-times-random.csv), seed 620704, tolerance $10^{-9}$. [Curve](two-times-data.csv) gives the high-band criterion. All results here are mathematical or simulated. In a wave array replace energy divided by $\hbar$ with angular frequency and count normalized intensities. There is still no derivation of individual detector outcomes or of the conversion constant.

**Decision.** Two finite observations replace a derivative at zero or a known coupling. The new requirement is a bandwidth certificate. The next question is whether an even simpler one-time constraint follows from the same width and the geometry of the observed receiver state.
