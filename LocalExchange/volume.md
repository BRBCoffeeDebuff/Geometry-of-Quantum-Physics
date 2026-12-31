# 61N · A volume bound for a train of flashes

[Index](README.md) · [Prior work and test design](volume-protocol.md) · [Program](volume.py) · [Data](volume-data.csv) · [Tests](volume-tests.csv) · [Probes](volume-probes.csv) · [Replay](README.md#replay)

Take one short flash and four copies at distinct earlier times. Test individual waveforms of unit energy. A receiver may favor one particular combination. How much brighter can it look than a train whose relative signs are changed randomly?

Here is a case where we can answer without adding up the sensitivities of every mode the detector might see. If the delayed reference and the random train give the same mean reading, and if the dimmer delayed path never wins, then **every normalized combination of those four flashes gives that very reading**. Phase can make no difference on this span. A calibrated interference peak would disprove the joint premises.

![Allowed gain in response as more room is left for cancellation. A hidden phase fools an upper-only check on one waveform.](volume.png)

## Why narrow the target?

Neither a paired reference nor randomized pulses supported on a proper finite subspace determine an unrestricted detector trace. Keep its tested effect unchanged on that span and add orthogonal modes, each with its own positive efficiency. All tested probabilities are unchanged, including every joint measurement with an auxiliary system when the signal part is confined to the original span. The trace can increase by any finite amount. This argument addresses unrestricted calibration. Prior restrictions on the unilluminated modes may supply further information.

The [61M comparison](budget.md) bounded every waveform on the half-line given global trace information. Here the target is the **best linear combination of a specified finite family**. We can use a smaller experiment because we ask a narrower question.

## The volume argument

Let $u_0$ be a unit waveform supported near age zero, and $u_j=S_{\tau_j}u_0$ for $N\ge2$ distinct increasing ages. Choose the pulse duration shorter than all separations so that, on delaying by $\tau_j$, the earlier indices $i<j$ have not yet reached the observation time. Assume a common positive quadratic response $Q$ and $Q\succeq w S_{\tau_j}Q S_{\tau_j}^\dagger$ for those shifts, as in [61J](coherent.md). For an intensity reading subtract calibrated backgrounds. For a conventional single-excitation test use the detector effect, with no input-independent dark signal left unaccounted for. No trace normalization is needed.

Put $V=Q^{1/2}$ and $G_{ij}=\langle Vu_i,Vu_j\rangle$ for $1\le i,j\le N$. Three readings are useful.

* $F=\|Vu_0\|^2$ fixes $d=wF$, the reading of the delayed reference.
* $P$ is the mean for the unit waveform $N^{-1/2}\sum_j s_j u_j$, for fresh independent equally likely signs $s_j$. Since products of distinct signs average to zero, $NP=\operatorname{Tr}G$.
* $H$ is the reading on a prespecified unit superposition in that span. In the experiment below use all positive signs.

Add to $u_j$ any combination of $u_i$ with $i<j$. On delay by $\tau_j$ those added signals disappear before the deadline. Thus the open response is always at least $d$. Minimizing over the added amplitudes gives
$$
\mathrm{dist}^2(Vu_j,\mathrm{span}\{Vu_i:i<j\})\ge d.
$$
If $d>0$, all image vectors are independent. Their squared volume is their Gram determinant and equals the product of those squared distances by orthogonalization. Therefore $\det G\ge d^N$. With $d=0$ the inequality holds trivially.

If the largest eigenvalue is $\lambda$, the other $N-1$ eigenvalues have sum $NP-\lambda$. Their product is at most the product for equal values. Thus $P\ge d$, $H\le\lambda$ and
$$
\boxed{\lambda\left(\frac{NP-\lambda}{N-1}\right)^{N-1}\ge d^N,\qquad P\le\lambda\le NP .}
$$
The left side decreases from $P^N$ to zero on this interval. The upper root gives a single upper bound for every possible choice of test pulse in the span. At $P=d>0$ all eigenvalues equal $d$, so $G=dI$. At $P=0$ positivity gives the zero matrix.

## In what sense is the upper bound sharp?

For the **successive distance restrictions alone** it is sharp. This follows from [geometric mean decomposition](volume-protocol.md). An explicit construction is useful. Choose $0<\beta<\lambda$, let $d=(\lambda\beta^{N-1})^{1/N}$, and choose a unit vector $v$ with cumulative squared components
$$
\sum_{i=1}^j |v_i|^2=\frac{(d/\beta)^j-1}{\lambda/\beta-1}.
$$
They increase from zero to one. Set $G=\beta I+(\lambda-\beta)vv^\dagger$. Each leading $j$-square determinant is $d^j$ by the single nontrivial eigenvalue of its rank-one increment. Thus every squared distance is $d$ and the eigenvalue bound is attained. The construction does not guarantee extension to a full delay-ordered response on arbitrary inputs. Some examples in the [algebraic checks](volume-tests.csv) use abstract distance units rather than a bounded reference efficiency $d/w$. No physical sufficiency follows from them.

## Two known devices and one failed control

Use $w=1/4$ and four copies. The coherent device accepts just the mode with components proportional to $(1,1/2,1/2,1/2,1/2)$ in order $0,1,2,3,4$. The power device has the diagonal of the same projector. In ordinary optics, one is a passive mode combiner leading to a selected output, the other uses distinct attenuated modes at a common bucket. A single excitation with conventional measurement gives the following ideal probabilities. The same matrix formulas give mean power fractions for classical waves.

| Device | Reference $F$ | Random $P$ | All positive $H$ | Actual best in the span |
|---|---:|---:|---:|---:|
| Combined waves | 0.5 | 0.125 | 0.5 | 0.5 |
| Alternating signs in the combiner | 0.5 | 0.125 | 0 | 0.5 |
| Separate powers | 0.5 | 0.125 | 0.125 | 0.125 |

The exact upper ceiling is 0.125. **The registered upper-only test misses the alternating combiner.** Its chosen pulse is perfectly dark. At exact equality $P=d$ the stronger conclusion $G=dI$ also rules out zero. This observation motivates a separate finite-error comparison. We keep the original rejection results unchanged.

For the known aligned alternative a simpler control is available. Use weights $(1,1,1,-3)/\sqrt{12}$. The open coherent response is zero. Delay to leave just the last bin and the reading is $3d/4=0.09375$. The power device gives 0.125 before delay. This tests a known cancellation. The determinant bound quantifies a whole span when the receiving mode is unknown.

## Precision and independent checks

Use the [fixed plan](volume-protocol.md) with 40,000 fresh trials per condition. Randomize the order of the three groups, with independent sign choices on random trials. Do not select trials by click time. On each trial use independently calibrated unit excitations, phase control, temporal support and a common response. Bound absolute errors from preparation, recovery, gate timing, dark rates, loss calibration and missing data by 0.002 per frequency. The illustrative experiment assumes trusted $w$, with any remaining error in $wF$ propagated before testing.

With sampling allowance 0.01 for each rate, simultaneous coverage failure is at most $6\exp[-2(40000)(0.01)^2]<0.00202$ by Hoeffding. Use $P_+=\widehat P+0.012$, $d_-=w[\widehat F-0.012]_+$ and $H_-=\widehat H-0.012$. Reject if $d_->P_+$ or $H_-$ exceeds the upper root using $P_+,d_-$. This is conservative since increasing available trace or decreasing the required determinant can only enlarge the ceiling. At the nominal rates the ceiling is 0.26561. The aligned value remains well above it. A failure to reject is inconclusive.

[The program](volume.py) enumerates signs, compares determinants with direct least-squares residuals and checks positive shifted mixtures, including all integer shifts through the reference period on the compressed matrix. It also tries 150 random complex factors for each of 2, 3, 4 and 8 modes and verifies the constructed extremizers, tolerance $10^{-9}$. The [control table](volume-probes.csv) gives the upper-only rejection frequencies in 20,000 simulated experiments per device, seed 611453. All aligned experiments rejected and none of the other two did. This is simulation at nominal settings. It is not proof of unit power.

**Assessment.** A volume and two rates suffice to bound the response on a prescribed subspace, with a third rate to try to disprove it. This replaces the very large illustrative calibration of 61M only after relinquishing its guarantee on all other modes. The optical calculation uses conventional interference and the quadratic rule. Geometry has explained a constraint on the count table, not the origin of single clicks.
