# 89T · What two arrivals remember

[Index](README.md) · [Prior work and test design](pairarrival-protocol.md) · [Program](pairarrival.py) · [Data](pairarrival-data.csv) · [Density operators](pairarrival-twirl.csv) · [Relative delay](pairarrival-jitter.csv) · [Controls](pairarrival-controls.csv) · [Counts](pairarrival-records.csv) · [Trials](pairarrival-trials.csv) · [Precision](pairarrival-budget.csv) · [Replay](README.md#replay)

Give each of two photons the same three frequencies with equal weights. Reverse the phase of the highest frequency in both photons. If every launch has its own fresh, uniformly random start time, the change is completely invisible. If both photons **share** a start time, even a start time we never learn, it becomes visible in the comparison of two ordinary detector labels after frequency mixing.

With five output labels and perfect tags, the chance of a match falls from $19/45$ to $11/45$. With independent random starts both chances are $1/5$. Each individual instrument sees five equally likely labels in every case after averaging. The information lives in the joint records.

![Counting all pairs under a common start and under two independent starts. Bars give model probabilities and dots show simulated fractions.](pairarrival.png)

The bars include the illustrative losses and accidental tags below. Points are simulated fractions over 4,000 triggers per setting with twice the marginal standard error. A different trial may produce a different difference. The case with independent origins tests the importance of synchronization.

## Which clock is absent?

Take one photon in each of two distinguishable input ports. In a single occupied spatial and polarization mode let $|k\rangle$ denote the line at $\omega_c+k\Omega$, $0\le k<d$. For a shift $\theta=\Omega t$ modulo a full turn, use the sign convention

$$
|\psi_z(\theta)\rangle=d^{-1/2}\sum_k z_k e^{ik\theta}|k\rangle,\qquad |z_k|=1.
$$

The common carrier contributes an irrelevant phase. Uniform averaging of the density operator kills every off-diagonal entry and gives $I/d$. All measurements on that photon and any independent ancillary system have identical statistics for every $z$. Independent uniform draws for each photon leave $I/d\otimes I/d$, even if the receiver can store both and process them jointly.

This conclusion requires an independently erased origin. A fixed unknown origin across repeated pulses can be fitted. With a calibrated timing reference one can project onto candidate pulse modes or use [spectral shearing](https://arxiv.org/pdf/1709.05248#page=2). A source revealing a clock in an auxiliary channel also changes the problem. A joint test on two synchronized preparations uses two photons. An ideal two-photon absorption detector gives zero on a single incident photon.

## Compare labels at two separate instruments

In each arm mix the $d$ lines with an isometry
$V_{\ell k}=e^{-2\pi i\ell k/L}/\sqrt L$, $0\le\ell<L$, $L\ge2d-1$. This is a finite Fourier analyzer, realizable in the model by embedding in $L$ modes with unused vacuum inputs. The two networks require a calibrated relative phase convention. Frequency conversion may require a drive. The labels are output ports and need not be timestamps. Finite-width time gates integrate a distribution and generally have different coefficients.

For $g(x)=\sum z_k e^{ikx}$ the conditional label probabilities are $p_\ell=|g(\theta-2\pi\ell/L)|^2/(Ld)$. With the same $\theta$ and a product of the two prepared copies the match probability is

$$
q=\sum_\ell p_\ell^2=\frac{J}{Ld^2},\qquad J=\langle |g|^4\rangle .
$$

This is exact for each common displacement. The sampled fourth power has no nonzero frequency divisible by $L$. At $L=2d-2$ the two extreme terms alias into the average and add $2\operatorname{Re}\{(z_{d-1}\overline z_0)^2e^{iL\theta}\}$ to the inferred $J$. A relative timing error $\Delta/\Omega$ changes $J$ to $\langle |g(x)|^2|g(x+\Delta)|^2\rangle$. Independently randomizing $\Delta$ gives $d^2$, hence $1/L$. One simple control keeps the same analyzer settings and randomizes just that delay.

For the registered source and calibrated ideal $q$, use $e=1-Ld^2q/J_*$ with $J_*=(2d^3+d)/3$. [89S](brightlimit.md) bounds relative squared waveform distance after delay and common phase by $0.68e$ when $e\le0.0032$. Statistical and calibration uncertainty must enter before applying the threshold. The three-tone contrast experiment tests visibility, with much coarser precision.

Classical fields passed through the same networks give the same normalized port powers and the same overlap of the two power profiles. The one-photon count model additionally assumes a source and the Born probabilities. No inference about a universal energy packet follows from matching labels.

## Which measurement can flag an impossible record?

There are $n_s$ ordered pairs $i+j=s$ in the band. Let
$|b_s\rangle=n_s^{-1/2}\sum_{i+j=s}|i,j\rangle$ and $P_s=|b_s\rangle\langle b_s|$. Three effects are worth keeping separate.

| Accepted outcome | Effect on two input photons | Aligned probability |
|---|---|---|
| Equal labels from separate analyzers | $\sum_s(n_s/L)P_s$ | $J_* /(Ld^2)$ |
| Uniform microscopic combination amplitude $1/\sqrt d$ per pair in a sum | $\sum_s(n_s/d)P_s$ | $J_*/d^3$ |
| Coherently project onto the equal direction in each sum | $P=\sum_s P_s$ | 1 |

The first row follows by summing the phases over the equal labels. The second uses one output per sum and a contraction with largest singular value one. The last requires different couplings for different sums. A real upconverter must be calibrated, as the [two-photon measurement formula](https://arxiv.org/pdf/2101.06360#page=4) makes clear.

Every aligned input $|\psi_1(\theta)\rangle^{\otimes2}$ is a sum of $|b_s\rangle$ with coefficients $\sqrt{n_s}e^{is\theta}/d$. Varying the time spans their whole space by Fourier inversion. Any accepting effect $0\le E\le I$ with unit acceptance on all those inputs must be the identity there, since the positive operator $I-E$ annihilates each input. Therefore $E\ge P$. This proves optimality for **zero false rejection** on that family. It does not optimize a test with allowed false alarms. Single-copy aligned pulses already span the full one-photon space.

With independent random starts the joint pass probability is $\operatorname{rank}(P)/d^2=(2d-1)/d^2$. With synchronized pure copies and flat magnitudes it equals one precisely for constant phase increments. Compare $(i+1,j)$ with $(i,j+1)$ within every sum. At three tones the reversed example passes with probability $19/27$, leaving an ideal flag rate $8/27$.

No nonzero **separable rejection effect** has zero false rejection on all aligned inputs. A positive separable effect is a sum of positive multiples of rank-one product effects. Each term must vanish individually on the aligned inputs. A product amplitude on those inputs is the product of two polynomials in $e^{i\theta}$. If it vanishes for all angles, at least one polynomial is zero. This is the [Bhat subspace](https://arxiv.org/pdf/quant-ph/0409032#page=3) and the [Chefles detection condition](https://arxiv.org/pdf/quant-ph/0302066#page=3). It covers local processing and classical communication with no additional shared entangled resource. Separate detectors can still produce a useful statistical contrast, as above.

## Two false positives for a stronger interpretation

* Relax spectral calibration. A normalized amplitude proportional to $0.8^k$ passes $P$ perfectly because its pair product depends only on $s$. Its strengths differ from the specified source.
* Relax conditional independence. The entangled state $|b_{d-1}\rangle$ has single-arm state $I/d$ and passes $P$ perfectly. Its coincidence probability is $d/L$, **above** the aligned product value for $d>1$. Treating this as a negative waveform error would expose a broken interpretation. A shared random delay of aligned products also passes perfectly with completely mixed unconditional marginals. Neither observation certifies pure individual emissions without assumptions on the source.

## Keep the misses

Use a fixed trigger gate containing one nominal pair and one tag per arm at most, with sufficient spacing for recovery. Assume independent efficiency $\eta=0.70$ and a uniform accidental tag with probability $b=0.001$ on a miss. A real tag takes priority in this idealized readout. Put $u=\eta+(1-\eta)b$. Then no tags occur with probability $(1-u)^2$, each single-arm outcome with $u(1-u)$, and two tags with $u^2$. Of all launches,

$$
p_{\rm same}=\eta^2 q+(u^2-\eta^2)/L,\qquad
p_{\rm different}=u^2-p_{\rm same}.
$$

For three lines the unconditional same-label rates are 0.206973 and 0.119862, giving a difference of **0.087111**. Use independent dark gates, relative-delay and phase scans, one-line transmissions and source number diagnostics. Bound multiphoton contamination, distinguishability faults and out-of-gate or unrecovered trials jointly by 0.005 of launches per setting, and additional probability bias by 0.002 per setting. Neither is a measured bound here. Uncontrolled label-dependent losses or correlations can invalidate the model.

For two independent groups of 4,000 attempts with the registered common origin, subtract the reversed-label rate from the aligned rate. Under a nonpositive ideal difference, allowing 0.014 total bias, Hoeffding gives a one-sided 0.005 threshold $0.014+\sqrt{\log(200)/4000}=0.050395$ rounded up. A discrepancy from 0.087111 larger than $0.014+\sqrt{\log(400)/4000}$ challenges this calibrated model at two-sided 0.005. Combined false rejection is at most 0.01 by a union bound. Neither decision uniquely tests quantum mechanics. The simulated difference was 0.09325. This is not experimental evidence.

Run **python3 -B LocalExchange/pairarrival.py** in the [pinned environment](README.md#replay), seed 89020. Direct tag draws use the two optical isometries. Explicit averaged density matrices, resolved sum projections and separate time integration agree within $10^{-9}$ in their overlapping tests. The checks include 508 sign profiles and a held-out 31-line test. The 40,000-attempt repeat is a sampling diagnostic only. The [protocol](pairarrival-protocol.md) records the prior results and limits of this comparison.
