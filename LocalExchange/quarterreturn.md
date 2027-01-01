# 74K · A dark return can certify a split in the original sweep

[Index](README.md) · [Prior work and test design](quarterreturn-protocol.md) · [Program](quarterreturn.py) · [Data](quarterreturn-data.csv) · [Archive](checks/quarterreturn-archive.csv) · [Audit](checks/quarterreturn_archive.py) · [Refinement](quarterreturn-steps.csv) · [Controls](quarterreturn-controls.csv) · [Optimization](quarterreturn-lp.csv) · [Power](quarterreturn-power.csv) · [Trials](quarterreturn-trials.csv) · [Replay](README.md#replay)

**Turn one returning contribution a quarter-cycle to the left and the other a quarter-cycle to the right.** The two port contributions now point in opposite directions. Anything left at the center points at right angles to both. A nearly dark central return therefore has only one explanation in the lossless model. Little stayed at the center and the two ports received nearly equal amounts.

This is simpler for the [original sweep](../PhaseRouting/README.md) than adding the randomized probes of [74J](portproduct.md). Use the existing phase-independent reset, set the two rotor offsets and measure the returning central **column**. There is no need to know the hidden winner or prepare the exact tie. Keep every preparation, including incomplete transfers.

![At duration 8 the two deposits are close and the opposite-turn return is small. At duration 1 both quarter-turn settings give large returns because little escaped.](quarterreturn.png)

At duration 8, the opposite setting gives a mean return of .005891 on the 12,800-point grid. The sharp bound below says at least **96.72%** of that grid must have delivered more than 20% of the initial action to **each** port. The full recorded triples give 100%. The new result uses one average and less information. [Note 13's interval proof](../PhaseRouting/FollowUp/deposits.md) already guarantees at least 20% on both sides for the entire uniform-input domain here.

## Two turns or just one

Take nonnegative fractions $q_0,q_1,q_2$ summing to one. In [the canonical model](../PhaseRouting/FollowUp/audit.md) these are the center remainder at the turn and the two action changes divided by incident action $N$. The prescribed reset has central-column amplitude
$$
 Z=q_0+q_1e^{i\delta_1}+q_2e^{i\delta_2}.
$$
The measured central-column fraction is $|Z|^2$. The overlap with the full initial wave also contains row phases and need not have this value. The result follows directly by expanding $[U^\dagger D U]_{00}$ in [the earlier derivation](../PhaseRouting/FollowUp/audit.md#fixed-input-tracking-and-two-notions-of-return).

Use $C_+$ for $(\pi/2,\pi/2)$ and $C_-$ for $(\pi/2,-\pi/2)$. Both are intensities $|Z|^2$. Then
$$
 C_+=q_0^2+(q_1+q_2)^2,\qquad
 C_-=q_0^2+(q_1-q_2)^2,\qquad
 C_+-C_-=4q_1q_2.                                               \tag{1}
$$
The center cancels identically in the difference. Interleaving independent settings on the same ensemble measures $4\mathbb E(q_1q_2)$. This lies between zero and the probability both are positive, since $4q_1q_2\le1$. The difference of means is required. Multiplying mean deposits would fail even when every pulse went entirely to a single port. The [prior coherence theorem](quarterreturn-protocol.md) already implies the product interpretation for the rank-one columns.

### Sharp consequences of one average

Put $R=\mathbb E C_-$, $b=\min(q_1,q_2)$ and $0\le h<1/2$. The two components of the returning arrow give
$$
 1-2b=q_0+|q_1-q_2|\le\sqrt{2C_-}.
$$
Averaging and using Cauchy–Schwarz, or counting how often $C_-$ can be large, gives
$$
 \boxed{\displaystyle
 \mathbb E b\ge\max\{0,(1-\sqrt{2R})/2\},\qquad
 \Pr(b>h)\ge\max\{0,1-2R/(1-2h)^2\}.}                           \tag{2}
$$
Indeed on every failure $b\le h$ we have $C_-\ge c_h=(1-2h)^2/2$. Also $\mathbb E q_0\le\sqrt R$. The lossless normalization is important to both bounds on sharing.

Both lower limits are separately sharp over arbitrary distributions of fractions with this one measured mean. For $R\le1/2$ take $q_0=\sqrt{R/2}$, one port $1/2$ and the other $1/2-q_0$ to attain the first. For $R\ge1/2$, a zero port allows every such return by varying the center. For the second, mix $(0,1/2,1/2)$ with $((1-2h)/2,1/2,h)$ in proportion $1-R/c_h$ and $R/c_h$ when $R\le c_h$. At larger R mix this failure state with $(1,0,0)$. These extremizers need not be realized by the fixed sweep. The strict inequality in $b>h$ includes equality at the threshold among the failures.

### What the original sweep predicts

Here are [archived averages](checks/quarterreturn-archive.csv) for $p=.7$ and 12,800 uniform midpoint inputs per duration. The product is computed per trajectory. Values are fractions.

| Duration | Same | Opposite | Difference | Mean at center before reset | Both over .20 | Lower limit from opposite only |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | .92437 | .92282 | .00155 | .96064 | 0 | 0 |
| 8 | .95526 | .00589 | .94937 | .02350 | 1 | .96727 |
| 16 | .80571 | .46357 | .34214 | .12010 | .28539 | 0 |
| 32 | .97747 | .28083 | .69664 | .01146 | .63406 | 0 |
| 128 | .999998 | .85094 | .14906 | .00000115 | .10617 | 0 |
| 512 | 1.00000 | .95256 | .04744 | below .000001 | .03570 | 0 |
| 2048 | 1.00000 | .98421 | .01579 | below .000001 | .01180 | 0 |

At duration 8 the first bound in (2) guarantees a mean smaller deposit of at least .44573, against .45913 recorded. At 32, one setting alone gives no positive 20% frequency floor. The second setting still bounds the frequency of **any** positive sharing from below by .69664. The two thresholds answer different questions. Independently, [the certificate](../PhaseRouting/FollowUp/certified.csv) places both ports at least at .20 on a fraction at least $3853/8192$ at duration 32. Thus (1) predicts a difference at least $.16(3853/8192)$ for the continuum in that model. At duration 8 the corresponding rigorous floor is .16. The much larger grid estimates are numerical.

## Proof-breaking controls

The derivation of (1) does not use equal links, the detuning rule, the input ensemble, adiabatic following or the winning label. The predictions in the table use the actual sweep and the stated preparation. At the duration-32 tie, changing the link angle to .2 still obeys (1) but reduces the smaller deposit from .49650 to .03919. Zero coupling gives unit return in both settings. Exchanging the physical ports and exchanging the gain and input shares leaves the opposite intensity unchanged by complex conjugation.

* **Literal inverse.** Undoing the phase-dependent evolution gives unit return for both settings. The midpoint product can be large, but the inverse erases the deposits. In the [control table](quarterreturn-controls.csv) all quantities other than returns are calculated from the forward occupations, including in the broken rows.
* **Loss.** In the specified control attenuation .05 on branch 2 acts on both legs. Backward propagation is still the adjoint of the attenuated forward operator in the untagged frame. The product in (1) survives as a product of forward intensities. Yet only .51749 of the norm remains at the turn. The opposite return .05755 would falsely imply both over .20 on at least 68% of identical trials, while the smaller fraction is only .13600. The table deliberately preserves this false inference. With a known survival floor $\ell>2h$, replace $1-2h$ by $\ell-2h$ for the bound on **intensities**. A reservoir measurement under loss needs a new torque and loss balance.
* **Offsets and reset.** A .2 radian error in one opposite offset shifts the tie return from .000049 to .01126. Using only .89 of the prescribed reset coupling breaks the product identity. If the angular errors are at most $\epsilon$ and the rest of the model holds, the return amplitude shifts by at most $\epsilon(q_1+q_2)\le\epsilon$. Thus one may replace an upper bound $R_u$ on the actual opposite mean by $(\sqrt{R_u}+\epsilon)^2$ for the ideal quantity. Do not count the same systematic twice.

## What a laboratory could falsify

An oscillator emulator can store and reverse the intermediary coherently while measuring the central return. Calibrate offset, residual loss, link stability, frequency response, normalization and reset with independent preparations. Occasionally measure the individual rotor changes directly on separate runs to check the transfer law. The readout must resolve the central **column** irrespective of the row. A calibrated value outside the allowed range indicates a problem with the design. Keep failures and never silently renormalize.

For the sole prospective comparison at duration 8 and $h=.20$, the null that at most .75 of launches have $b>.20$ implies $R\ge .045$. Under an absolute mean bias at most .003 and $n=32768$ independent readings bounded by 0 and 1, reject that null only if
$$
 \overline C_- < .045-.003-\sqrt{\log(1000)/(2n)}=.031733\ldots .
$$
One-sided Hoeffding gives size at most .001. Even the 256-point estimate .0058901 plus .003 bias and the .010267 sampling allowance clears the threshold. For a binary return comparator this means at most 1,039 returns. Binomial sums give power above .999 at the specified rival mean with worst bias. All 20,000 simulated rival runs rejected, none of the boundary controls did. At 512 readings the conservative test cannot reject. This design conditions on the assumptions in (2), especially lossless normalization. The grid is not a collection of independent experimental trials.

**Ordinary physics comparison.** Propagating a classical column and propagating a single excitation through a number-conserving quantum interferometer give the same central return. In the second case $q_i$ are occupation probabilities conditional on the programmed input. Their product is coherence information. Equation (2) does not imply two detection events or two fractional photons. Reading the forward path projectively before the reset destroys the required interference. Only a separate, validated transfer law interprets the fractions as simultaneous rotor deposits. A dark return by itself cannot establish physical quantization.

## Independent checks

* Run `python3 -B LocalExchange/quarterreturn.py` in a disposable copy. Seed 74011. The adaptive solver directly evolves both phase-dependent forward and phase-independent backward generators. The largest product-identity residual on its nominal grids is below $10^{-9}$. A different fourth-order method composes exponentials of Hermitian matrices. On selected inputs through duration 2048 the finest results differed by less than $10^{-6}$. At duration 8 the 64, 128 and 256 midpoint estimates of the opposite mean are .00588168, .00588840 and .00589008. These differences concern input quadrature. [Simplex optimizations](quarterreturn-lp.csv) recover the probability floor to $10^{-9}$ on a 200-division grid containing its extremizers.
* Run `python3 -B LocalExchange/checks/quarterreturn_archive.py` at the repository root. This separate check verifies the archived gzip digest and compares all 179,200 old trajectories, including the .17 gain control, with [the comparison table](checks/quarterreturn-archive.csv). Use `--write` only to regenerate that table in a disposable copy. The source data remain intact.

**Decision.** Prefer the opposite quarter-turn when the existing reset is trustworthy and a strong split is predicted. Keep two settings for the mean product. Both exploit the original phase geometry. No new detector postulate, shorter spacetime path or physical scale follows. The most consequential failure is that loss can darken the return without the promised branch intensities. [74L](zeroreturn.md) tests a zero-offset control and separates branch intensity from rotor gain.
