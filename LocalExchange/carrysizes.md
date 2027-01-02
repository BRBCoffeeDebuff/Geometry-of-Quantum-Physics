# 83W · Which sizes survive a change of color?

[Index](README.md) · [Prior work and test design](carrysizes-protocol.md) · [Program](carrysizes.py) · [Data](carrysizes-data.csv) · [Path sums](carrysizes-paths.csv) · [Aliasing](carrysizes-alias.csv) · [Rate designs](carrysizes-trials.csv) · [Replay](README.md#replay)

**A delay can favor one color without making any new colors.** Make many faint copies of a pulse, with different delays, and interfere each with the wave in the surviving path. Each step changes the relative brightness of the colors a little. Repeating the steps can reshape a spectrum almost arbitrarily within the original supply of frequencies.

Can the amount of action stay the same? An ordinary classical pulse loses action to the other exits. In the fixed photon number experiment, sometimes **all** the photons emerge together from the chosen exit. If we can identify that event, the pulse can have a different spectrum and still have its original number. This distinction supplies a conditional way to carry a spacing from one spectrum to many others. The optical paths alone do not guarantee it.

![A reshaped spectrum follows its low frequency target. For ten incident excitations it is rare for all of them to emerge at this exit.](carrysizes.png)

## What must survive

Let $x=\omega/\omega_*>0$. A shape $\mu$ is a probability distribution of spectral **action**, for example the normalized traveling wave energy spectrum divided by $\omega$. Let $S_\mu$ be the possible action labels of one specified preparation family at that shape, all in the same physical units. Require the following.

1. **Shape suffices for eligibility.** Spectral phase, source history and which cascade produced the shape do not further restrict the set of available labels. No initial spacing or value is prescribed.
2. **Successful filtering.** For a real $a$ sufficiently close to zero of either sign and any $t\ge0$, a positive probability branch retains the input label and has shape
$$
  \mu'=\frac{|m|^2\mu}{\int |m|^2d\mu},\qquad
  m(x)=\frac{1+a e^{-itx}}{1+|a|}.
$$
The delay is $t/\omega_*$ seconds. A splitter and recombiner with path weights $1/(1+|a|),\,|a|/(1+|a|)$ and a possible sign flip realize this amplitude. Each subsequent stage can use the same premise.
3. **Closure.** At fixed label the set of eligible spectra is closed in total variation within the domain. We use probability laws on positive frequencies, optionally restricted to finite first moment. Intermediate filter outputs belong to the domain.

The second premise concerns the *selected* preparation. The transfer function describes the classical waves as well, but their total surviving action is generally reduced. A blank in an inefficient monitor is insufficient to justify this premise. Closure can admit limits whose direct preparation would require unbounded resources.

**Result.** If $\nu\ll\mu$ (every set absent under $\mu$ is absent under $\nu$), then $S_\mu\subseteq S_\nu$. In particular, all shapes with the same null sets share exactly the same size set. This includes any two densities strictly positive almost everywhere, even if the ratio between them is unbounded. For a nonzero, finite-duration real field of finite action, the Fourier transform is entire by integration on a bounded interval and its real zeros are isolated. Its normalized action density is therefore positive almost everywhere. The statement uses the real field, without assuming a strictly positive-frequency waveform also has compact time support.

## Proof using small delayed copies

For any real $c$, repeat the same filter $r$ times with $a=c/(2r)$. Uniformly in $x$, as $r$ grows,

$$
 r\log|m(x)|^2=c\cos(tx)-|c|+O(c^2/r).
$$

This follows by expanding the two logarithms for $|a|<1/2$. Products for a finite sum $P(x)=\sum_j c_j\cos(t_jx)$ approach the multiplier $\exp(P-\sum |c_j|)$ in intensity. Every finite cascade has a positive probability successful branch. Normalization cancels the constant. By closure the normalized tilt $e^P\mu/\int e^P d\mu$ is eligible at the same label.

Write $f=d\nu/d\mu$. Clipping $f$ to $[e^{-B},e^B]$ approximates it in $L^1(\mu)$ as $B$ grows by dominated convergence. For fixed $B$, approximate its bounded logarithm in $L^1(\mu)$ by a continuous function clipped to the same log bounds, using regularity of finite Borel measures. On $[0,L]$ the coordinate $\cos(\pi x/L)$ is one-to-one. Polynomial approximation on $[-1,1]$ gives a finite cosine sum with harmonics $j\pi/L$ and a constant. Its uniform bound $B+\epsilon$ persists **on the entire half-line** by reflection and periodicity. Thus the tail error in the logarithm costs at most $(2B+\epsilon)\mu(x>L)$ and can be made arbitrarily small. Exponentiation on this bounded range is Lipschitz. Taking the approximations in this order and normalizing gives convergence in total variation. A final use of closure proves inclusion. Every finite output is absolutely continuous with respect to the input and this property is closed in total variation, so the reachable closure in shape is exact.

The proof works also with the stronger norm weighted by $1+x$ for finite first moments, using the finite measure $(1+x)\mu$ in all approximation steps. It never needs a state concentrated at an exactly monochromatic line.

## Where a spacing transfers and where it fails

* If [83V](pulsezeros.md) supplies $S_\mu=A_*\mathbb N_0$ at one reference, the same lattice holds on its equivalence class. Its worked energy law, even if identified with the spectrum, has **no weight below 1/8**. Starting from it cannot produce a shape with weight there. A broadband shape dominating that example can only have labels in that lattice, with no guarantee that every multiple occurs.
* A small change gives a reference example with no gap. Mix a fraction 0.01 of the $x e^{-x}$ density into the ideal 83V law. The transform changes by at most 0.02 throughout the right half-plane. The [64-edge analytic polygon](pulsezeros-mesh.csv) has margin above 0.079 before interpolation error below 0.0044. Thus the continuous contour retains one turn. This is a different preparation, requiring its **own** ordering, pooling and size calibration.
* A hard gap permits a countermodel. Allow integer sizes everywhere and extra half-integer multiples on shapes supported above 1/8. This obeys all three conditions since filtering cannot fill the gap and the gap condition is closed. Without closure, extra sizes can live just on the orbit of a single input under finite filters, whose density ratios to that input remain bounded above and away from zero. Even strictly positive spectra need not then have the same sizes.
* With only integer multiples of one fixed delay, two lines separated by a full period keep their initial ratio. The [alias control](carrysizes-alias.csv) starts at equal weights and cannot reach 90/10. No conclusion is made for a restricted delay range with uncontrolled dispersion.

## Device and numerical checks

For a fixed $n$ bosons in the same mode, the single creation operator transforms to a sum of transmitted and rejected creation operators. Projection onto vacuum in every rejected port keeps only the all-transmitted term, of probability $p^n$, with $p=\int|m_{\rm total}|^2d\mu$. All $n$ remain in the normalized transmitted mode. A coherent input of mean $n$ instead yields independent coherent outputs, vacuum probability $e^{-n(1-p)}$ in the rejected ports, and mean transmitted number $np$ even given vacuum there. A deterministic classical wave of action $A$ sends $pA$ through. A classical model with $n$ independent equal-action packets drawing frequencies from $\mu$ and passing at the wave intensity fractions also reproduces the fixed-number filter statistics. It inputs the spacing.

Run **python3 -B LocalExchange/carrysizes.py** in the [replay environment](README.md#replay). Deterministic, no seed. For normalized input $x e^{-x}$, the target tilt is $\exp(b e^{-cx})$. Direct integration gives the cosine coefficients on $[0,L]$,

$$
 c_j=\frac{2bc(1-(-1)^j e^{-cL})}{L(c^2+(j\pi/L)^2)}.
$$

The code propagates complex amplitudes with these settings. An independent check convolves path coefficients and integrates each delay difference with the exact transform $(1+it)^{-2}$. The maximum discrepancy at four harmonics drops from $4.11\,10^{-8}$ or less to below $1.03\,10^{-8}$ when halving the frequency step. The cutoff at 40 omits $41e^{-40}$ of the input. At 64 harmonics and 16 repeats the primary and held-out total variation distances are 0.00287 and 0.00075. Increasing repeats at fixed truncation sometimes **worsens** the approximation. On the primary cascade, $p=0.311$ leaves only about 8 successes per million ten-excitation launches. There is no uniform cost claim.

For a short prospective comparison, use only the four-stage $b=1.8,c=1$ setting, one fixed excitation versus a coherent pulse of unit mean. Record every rejected-port blank flag jointly with the transmitted action estimate and spectrum, including failed trials. The ideal all-blank rates are 0.76848 and 0.79333. With 10,000 independent launches reject the fixed preparation prediction when the observed rate differs by more than 0.02128, allowing 0.005 systematic and a two-sided 1% Hoeffding test. Nominal power against the coherent rate is 81.2%. The other [planning rows](carrysizes-trials.csv) are exploratory. Bound the bias using separate monochromatic transfer scans, vacuum and known input controls for dark events, missed rejections, launch purity, leakage and monitor dead time. Ordinary loss can spoil the inference even if the spectral plot looks good. This rate test addresses a single survival prediction, insufficient to establish the label of the survivor or closure.

**Assessment.** A common set of sizes can be transported without assigning a new unit at every color. The demanding input is the ability to retain an entire label on a selected branch. Neither time delays nor continuous action minimization supplies that input. We still need a link to the amount on one launch.
