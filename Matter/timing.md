# 25F · Can a timing rule make independent photons appear to repel?

[Plan](../RESEARCH_PLAN.md) · [Earlier exchange test](exchange.md) · [Prior results and frozen comparison](timing-protocol.md) · [Code and data index](README.md#research-record)

## The same records, three answers

Send one photon into each side of a balanced beam splitter. Each photon is spread over four times, three nanoseconds apart. Both have the same chance of arriving in each slot, in the ratio 1 to 2 to 2 to 1. The second has its wave turned upside down in the second and fourth slots. Mark the second photon with an orthogonal polarization on half the trials so the two alternatives can be told apart. Keep every trial.

**Do unmarked photons come out on opposite sides more often?** Counting all times gives exactly half the pairs in either run. Counting only detections within 4.5 ns of each other gives 44.44% unmarked and 36.11% marked. Giving nearby detections progressively more credit, down to zero at 4.5 ns, gives average scores of 14.81% and 21.30%. The sign reverses.

![Changes in the two detection times and the resulting rates under three electronics models](timing.png)

The diagonal and the neighboring squares have opposite signs. The hard cutoff includes both at full strength. The sloping weight weakens the neighboring squares. The full count includes more distant squares that cancel the entire change. No photon had to change its statistics.

**Result for review.** In the ideal experiment below, **1/12 extra coincidences per launched pair** is the largest possible excess from a symmetric hard time-difference cutoff for independent photons, even allowing classical mixtures of product states. The four slots attain it. Time-dependent enhancements were observed long ago, including [Specht et al., Fig. 2](https://arxiv.org/pdf/0905.4583). The precise extremum for this gate is the remaining claim. [Search scope and limits](timing-protocol.md#screen-before-derivation-and-computation). Priority unresolved.

**What an instrument would measure.** With a calibrated trigger, record each detector's first tag or its absence, including late pairs. Compare the per-trigger scores for the two polarization settings. In the specified imperfect instrument the ordinary two-click rate stays at 31.25% in both settings. The hard-window difference falls to +5.14 percentage points. The triangular difference is −3.82 points. Shifting the right-hand clock by 3 ns flips both signs. These are predictions for a proposed apparatus. No experimental data were collected.

## Which time comparisons preserve the sign?

Assume a lossless, frequency-independent 50/50 splitter with equal propagation delays, one photon in each pure input, normalized temporal amplitudes $\phi,\psi$ in the same internal mode space and ideal time resolution. Add a separate, fully distinguishable label in the reference run, leaving optics and response fixed. Write $f(x)=\langle\phi(x),\psi(x)\rangle$, so $\int |f|\le1$. In continuous time $f$ has units of inverse time. Take dimensionless symmetric weights $0\le W(x,y)\le1$ and score zero for a missing port. All differences below are parallel minus labeled.

The two alternatives for a left detection at $x$ and a right detection at $y$ have amplitudes $\phi(x)\otimes\psi(y)/2$ and $-\psi(x)\otimes\phi(y)/2$ up to a common phase. Labeling removes the cross term. Thus

$$
\Delta_W=-\tfrac12 Q_W(f),\qquad
Q_W(f)=\iint\overline{f(x)}W(x,y)f(y)\,dx\,dy .
$$

No time ordering factor occurs. The left and right outputs distinguish the slots in the integral. Full weight gives the familiar $-|\langle\phi,\psi\rangle|^2/2$.

### A failed classical prediction

The [frozen protocol](timing-protocol.md#frozen-tests) predicted half the absolute contrast for unit energy per input. That prediction fails. Give classical waves one uniformly random relative phase $\theta$ per shot. In units of the input energy the two output intensities are $A(x)\pm\operatorname{Re}(e^{i\theta} f(x))$ with $A=(\|\phi\|^2+\|\psi\|^2)/2$. In the labeled run both intensities are $A$. Averaging the product of the fluctuating parts at $x,y$ gives $-\operatorname{Re}(\overline{f(x)} f(y))/2$. The **absolute change is equal** for the two mathematical observables. Same-input products raise the classical background. For identical pulses with full acceptance the classical product drops from 1 to 1/2 and the photon probability from 1/2 to 0. The fractional drops are 50% and 100%. The two observables have different units before normalization. Neither the intensity product nor a fractional action specifies a threshold click.

As a check after the correction, propagate both fields directly, including the orthogonal polarization, and average the observed products over 5 and 37 equally spaced phases. Each grid integrates the harmonics through order two exactly. [Classical comparison](timing-waves.csv). This is an algebra check, outside the confirmatory tests.

### Sign test

For finite slots, $\Delta_W\le0$ for every product input exactly when $W$ is positive semidefinite. Every complex direction can be scaled to $\sum |f_i|=1$ and realized with amplitudes $\sqrt{|f_i|}$ and $e^{i\arg f_i}\sqrt{|f_i|}$. The converse follows from the quadratic form. The same argument gives a test on integrable functions in continuous time, equivalent for continuous bounded kernels to testing every finite sample matrix by narrowing the pulses. A common mixture over preparations preserves each linear inequality. A reference run with a changed mixture can spoil it.

For the triangle $W(x,y)=(1-|x-y|/\tau)_+$, the score is the fraction of origins of a regular bin grid of width $\tau$ that put both detections in the same bin. For any fixed grid the quadratic form is the sum of squared absolute integrals of $f$ over its bins. Averaging preserves positivity. The box has nonnegative entries but fails this test.

**Area.** The triangle also maximizes the integral among continuous positive definite delay kernels supported in $[-\tau,\tau]$ with value one at zero. This is the interval case of the [Turán bound](timing-protocol.md). Sample with spacing $\tau/n$. The samples $a_k$ vanish at and beyond $|k|=n$. The polynomial $\sum a_k e^{ik\theta}$ is nonnegative by testing long Fourier vectors on the sample matrix and dividing by their length, then taking the limit. Its average on the $n$ roots of unity is one, so its value at angle zero is at most $n$. Multiply by $\tau/n$ and take Riemann sums to get area at most $\tau$. The triangle attains it. Area measures throughput for a flat difference density only.

## Sharp hard-window bound

Fix any finite $\tau>0$ and $W(x,y)=\mathbf1_{\{|x-y|\le\tau\}}$ on a line. For a complex measure of total absolute mass $M$ we show $Q_W\ge-M^2/6$. This includes the time overlap above. The proof uses the ordering of **one** time coordinate.

1. Start with finitely many real signed masses in increasing time order. If two like signs lie within the cutoff, their contribution including their mutual terms is the square of their sum. The remaining interaction is linear in how that sum is divided. Move the entire sum to whichever endpoint has smaller total energy. This preserves absolute mass and cannot increase $Q_W$. Iterate, deleting zeros.
2. Among the survivors edges connect only consecutive points. Otherwise a triple within the cutoff would contain two equal signs. The resulting components are alternating paths. On each, with magnitudes $x_i$ and mass $m=\sum x_i$, the energy is $E(x)=\sum x_i^2-2\sum x_ix_{i+1}$.
3. On any five consecutive positive magnitudes the variation $(1,1,0,-1,-1)$ has zero sum and zero energy. Along this line the energy including exterior edges is affine. Move to a nonincreasing endpoint until a magnitude vanishes. Delete it and repeat. No new edges can appear. Each surviving path has length at most four.
4. Pad with zeros to four. At $x_*=(1,2,2,1)m/6$ the gradient is constant and $E(x_*)=-m^2/6$. A zero-sum deviation decomposes into $(a,-a,-a,a)+(b,c,-c,-b)$. The cross term vanishes by reversal symmetry. Its energy is $6a^2+2(b-c)^2+2c^2\ge0$. Sum the component bounds using $\sum m^2\le M^2$.
5. For complex masses apply the real result to the real and imaginary parts separately. The squared lengths of their two absolute masses sum to at most $M^2$ by the Euclidean triangle inequality applied to $(|\Re f_i|,|\Im f_i|)$.
6. For a general nonzero measure sample $n$ independent positions from its absolute measure divided by $M$, each with mass $M/n$ times the local phase. The expected energy is $(1-1/n)Q_W+M^2/n$ because each diagonal weight equals one. Apply the finite bound and let $n$ grow. This avoids a continuity assumption at the cutoff. Zero mass is trivial.

In the four-slot example $f=(1,-2,2,-1)/6$, so the full sum vanishes. The box gives $5/18-4/9=-1/6$. The triangle gives $5/18-(4/9)/3=7/54$. Thus $\Delta_{\rm box}=1/12$ and $\Delta_{\rm triangle}=-7/108$. Nonoverlapping copies of the same finite pulse with support width less than 1.5 ns give the same box extremum with centers spaced by 3 ns. The exact triangular number uses discrete times. For any other positive cutoff rescale the whole pulse train. Infinite acceptance and zero-width acceptance cannot produce this excess.

## Instrument limits and a falsifiable comparison

For one photon per input and no background let $K_L,K_R$ map true times to reported times, with column sums at most one for losses. If the response is independent for the two detectors and identical in the two preparations, the effective weight is the symmetric part of $K_L^\top W K_R$. Matched responses up to constant efficiencies preserve positive semidefiniteness. For the hard window they also preserve the bound since mapping the signed overlap by the common response cannot increase its absolute mass. Unmatched clocks may break both arguments. With more than one photon in a port or a dark event the first tag can preempt another. Then this linear argument no longer describes all records.

### Counting independently of the sign bound

The [calculation](timing.py) expands number states on 16 output modes (two paths, four times and two polarizations). A detector with efficiency $\eta$ survives a slot with $r$ photons with probability $(1-\eta)^r(1-b)$, where $b$ is its dark probability per active slot. The first successful slot latches the detector for the rest of the pulse train. Take independent losses within each number state, shuttering between slots, dead time 30 ns and complete recovery by 100 ns. Add the discrete time-report errors after latching.

An independent calculation uses the two occupied single-particle columns $V$ and the diagonal efficiency mask $D$ on both time prefixes of lengths $i,j$. The probability of surviving both prefixes in the number sector $n,m$ is

$$
 (1-b)^{i+j}
 \frac{\operatorname{per}[(I-V^\dagger D V)_{n,m}]}{n!m!}.
$$

Repeat row and column one $n$ times and two $m$ times. The empty permanent equals one. This is the squared norm of the symmetrized surviving columns, obtained by summing the possible pairings. Difference the two prefixes to recover joint first slots, including misses. The implementation constructs the Gram entries from cumulative input overlaps with a different splitter phase convention. The two paths share the detector law and subsequent timestamp model.

The maximum discrepancy per joint probability across [216 sector comparisons](timing-checks.csv) was $1.08\times10^{-15}$ at tolerance $10^{-10}$. [2,048 signed random tests](timing-random.csv) with seed 250006 found minimum box energy −0.08658 and triangle energy +0.00786. Random search missed the extremum. Real paths were also reduced constructively. The grid and number sectors are exact for the postulated finite model. They give no experimental confidence interval and no bound for a different continuous response.

| Alternating pulses | Neither | Just one | Both | Hard change | Triangle change |
|---|---:|---:|---:|---:|---:|
| Ideal | 0 | 0.50000 | 0.50000 | +0.08333 | −0.06481 |
| Nominal | 0.04593 | 0.64154 | 0.31253 | +0.05138 | −0.03825 |
| Right clock 3 ns late | 0.04593 | 0.64154 | 0.31253 | −0.05138 | +0.02717 |
| Tenfold two-photon probability | 0.03997 | 0.60213 | 0.35791 | +0.05331 | −0.03974 |

The first three columns agree across label settings for this example. [All rates including late coincidences](timing-counts.csv) · [Both changes and controls](timing-contrast.csv) · [Complete tag probabilities with missing values](timing-tags.csv). For identical waves the ideal full difference is −0.5. Disjoint single slots give zero differences. The offset is a deliberate failed control. It even reverses the hard-window effect when the total counts are identical.

### Proposed check

Use the nominal apparatus of the [frozen protocol](timing-protocol.md#frozen-tests). Each input independently has number probabilities (0.02, 0.97, 0.01). Use efficiencies (0.82, 0.78), $b=10^{-4}$ and independent reported shifts (−0.25, 0, +0.25) ns with probabilities (0.1, 0.8, 0.1). Calibrate the photon sectors with number-resolving monitors, the pulse phases and splitter with independent interferometry, dark rates in shuttered runs, efficiency and recovery with singles and pulse pairs, and both absolute timing responses with a common isolated impulse sequence. Vary polarization to detect label-dependent changes. Relative clock error is especially dangerous. A 0.045 ns shift alone can change the triangular mean by up to $0.31253(0.045/4.5)=0.00313$ at the nominal double rate. For the box, separately bound all mass within the clock uncertainty of either edge.

Randomize label order, retain 60,000 independent launches per label and score both rules on the same trials. For four bounded means the union bound with two-sided Hoeffding gives simultaneous sampling radius $\sqrt{\log(160)/(2\cdot60000)}=0.00651$ rounded up, at 95% confidence. With independently guaranteed absolute bias at most 0.005 per mean, reject the nominal model if either measured contrast differs from its tabulated prediction by more than 0.02302. This coverage is conditional on the calibration bounds. Any probabilistic calibration failure needs its own error allocation. If that budget or trial independence fails, report the limitation. The other input shapes and electronics changes are diagnostics. They add no confirmatory claims.

## Decision

The simplest picture is the overlap of two alternatives in each time bin. The hard cutoff can pick out a positive sum from an overall zero. Reweighting the same data can guard the sign under matched response. This is an inference about the apparatus. The ideal argument uses two wave profiles, one relative label and a known optical transformation. The click predictions also import the number law, photon statistics, detector efficiencies, dark probabilities, latch and timing responses. No fit to data was made. The ordinary quantum derivation already uses these quantities. The geometry of the time comparison helps design a check, supplies no new dynamics and gives no advantage in predicting a single click. The next question is why relativistic fields should pair each spin with a particular exchange sign.
