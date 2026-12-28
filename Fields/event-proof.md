# 26Y · From an angular average to a sharp individual bound

[Reader explanation](event.md) · [Protocol and literature](event-protocol.md) · [26X theorem](sphere-proof.md)

## Claim

For the exact matched calibration of 26X take an arbitrary fixed trace-preserving quantum channel from one qubit to $M$ spins, $M$ finite and odd. The measurement is always the sign of the collective projection. For each state $\rho$ and analyzer $v$ compare its positive probability to $\operatorname{tr}[\rho(I+\sigma_v)/2]$. Let $\Delta$ be the supremum absolute difference. This concerns one local binary effect, with no entangled auxiliary test. Put $B=3e/2$. Then

$$
 \Delta\le\sqrt B\quad\text{if}\quad
 \sqrt B\le\sqrt{17}/2-2 .
$$

No stability against unknown independent rail rotations is assumed. To use a calibration with uncertainty, first bound the error for the **nominal** rule under the same fixed channel. A common drift that merely lowers the 26X gap need not preserve its sharper spin-half coefficient. Do not substitute a shifted rate into this formula without a new error budget.

## Put the overlap in one matrix

Since the readout ignores multiplicities and is block diagonal in spin, discard coherences between sectors for these statistics. Write the channel in Kraus maps to the individual spin factors with multiplicity and environment absorbed into the index. Let $h$ be the total probability of $j>1/2$ on the maximally mixed input. The singlet weight is
$f=\sum_{i:j_i=1/2}|\operatorname{tr}K_i|^2/4$
by singlet contraction. The remaining spin-half triplet has weight $1-h-f$. By [26X](sphere-proof.md#continuous-benchmark-and-upper-limit) the exact spin-half triplet failure is $2/3$ and the higher-spin gap is at least $1/6$. Hence

$$
 B\ge 1-h-f+h/4 .
$$

Rotate the list of spin-half Kraus matrices unitarily so that only one, $A$, can have nonzero trace. This aligns the vector of traces with a coordinate axis and preserves every output statistic. Define $r=1-\operatorname{tr}(A^\dagger A)/2$. It is the mean weight of all other maps. Since $h\le r$ and $f=|\operatorname{tr}A|^2/4\le1-r$,

$$
 B\ge 1-f-3r/4\ge r/4,\qquad f\ge1-4B.
$$

In the claimed range $f>1/2$ and $r<1/2$.

## Isolate a rotation

Write $A=UD$ with $0\le D\le I$ by trace preservation and polar decomposition. Its least singular value $d$ obeys $d^2\ge1-2r$ since the two squared singular values sum to $2(1-r)$ and each is at most one. Dropping global phase, take eigenvalues of $U$ to be $e^{\pm i\alpha}$. In that eigenbasis put $l=(D_{11}+D_{22})/2$ and $a=(D_{11}-D_{22})/2$. Then

$$
 f=l^2\cos^2\alpha+a^2\sin^2\alpha,\qquad
 a^2\le l^2,\qquad l^2+a^2\le1-r .
$$

It matters that the second term in $f$ is present. If $\cos^2\alpha\le1/2$, the right side is at most $(l^2+a^2)/2\le1/2$, impossible here. Thus $f\le(1-r)\cos^2\alpha$ and

$$
 |\sin\alpha|\le\sqrt{\frac{B-r/4}{1-r}} .
$$

A pure input $x$ changes by trace distance $\sqrt{1-|\langle x,Ux\rangle|^2}\le|\sin\alpha|$ under $U$. This bounds any individual probability change. Equality is possible when both eigenvectors have equal weight and the analyzer points along the difference of the two Bloch vectors.

## Charge the remaining channels

Let $Q$ be either sign projector for spin half. Other sectors can only add nonnegative probability to the contribution of $A$. The greatest possible downward change from the bare rotation at input $x$ is therefore bounded by

$$
 \|QUx\|^2-\|QUDx\|^2\le1-d^2\le2r .
$$

Indeed the two norms lie in $[0,1]$ and differ by at most $1-d$. For a positive difference $t$ their squares differ by at most $t(2-t)$. Apply the same argument to the complementary sign for the upward change. Completeness of the readout matters here. Maximizing over pure states suffices by convexity.

Combining these bounds gives
$\Delta\le\sqrt{(B-r/4)/(1-r)}+2r$.
For $B>0$ the reduction in the first term from $\sqrt B$ is

$$
 \sqrt B-\sqrt{\frac{B-r/4}{1-r}}
 =\frac{r(1/4-B)}{(1-r)(\sqrt B+\sqrt{(B-r/4)/(1-r)})}
 \ge\frac{r(1/4-B)}{2\sqrt B}.
$$

This pays for $2r$ when $B+4\sqrt B\le1/4$, as claimed. At zero error $r=0$ and the device transmits perfectly. Conversely a spin-half rotation by $2\alpha$ has exactly $e=(2/3)\sin^2\alpha$ by the second spherical moment. It achieves equality in the claimed bound, also for larger odd sizes by appending singlet pairs. The optimal constant at small error is settled. The maximum interval on which this is optimal is open.

## Independent checks and failure cases

[Code](event.py) · [Models](event-models.csv) · [Held-out channels](event-holdouts.csv) · [Plot](event_plot.py). The script constructs the positive projectors by diagonalizing spin matrices along the stored axes. It propagates both input poles, then independently contracts the singlet failure operator. On 160 random trace-preserving isometries with rotations, other spin-half maps and either spin 3/2 or 9/2 (seed 262500), the largest discrepancy was below $9\times10^{-16}$. Exactly 100 samples were in range. For each analyzer the extreme absolute eigenvalue of the input effect difference optimizes over all inputs. The largest change in the observed in-range maximum between 128 and 512 spiral directions plus Cartesian and calibration axes was 0.00005044. The scans give **lower** bounds on maxima. No analytic formula is used to generate the maps. Matrix checks used $10^{-10}$.

For the two adverse channels, let $p$ be the chance of routing input $|0\rangle$ to an alternative output. The retained map is $\operatorname{diag}(\sqrt{1-p},1)$. It contributes $(1-\sqrt{1-p})^2/6$ to $e$ from the triplet.

* Damping adds $\sqrt p|1\rangle\langle0|$ and contributes another $p/3$. At $p=1$ both inputs leave in the same spin, so $e=1/2$ and $\Delta=1$. For general $p$, the Bloch displacement has transverse scale $1-\sqrt{1-p}\le p$ and longitudinal change $-p(1+z)$. Half its length is bounded by $p$, attained at $z=1$.
* Escape adds $\sqrt p|3/2,-1/2\rangle\langle0|$. In the singlet test the other spin points down on that branch, giving mean $\langle C\rangle=1/2$ and failure $1/2+(2/15)/2=17/30$ on weight $p/2$. This adds $17p/60$. At $p=1$, $e=0.45$ but an input pointing up produces only the negative sign along $z$. Thus even the weaker claim of validity through 45% error fails.

## Inference and replication

Use independent Bernoulli launches with randomly sampled matched axes and poles. Fix $N=30000$, $\alpha=0.01/4$, and an independent absolute calibration budget $b=0.0002$ for each rate. With $k<N$ failures use $U=\min(1,\operatorname{BetaQuantile}_{1-\alpha}(k+1,N-k)+b)$, or one at $k=N$. For each separate frequency use two-sided Clopper–Pearson limits with tail $\alpha/2$ and widen both ends by $b$. The union bound gives 99% coverage for the four statements. Once $e\le U$ the bound holds simultaneously for all inputs and analyzers of the same channel. Additional drift in the future readout requires additional uncertainty. Outside the sufficient interval revert to the weaker [26X bound](sphere-proof.md#what-the-weight-controls).

To exclude $\Delta\ge0.05$ require $U<2(0.05)^2/3$, or at most 26 failures at the selected size. With zero failures, 4,083 checks suffice. [Primary counts](event-counts.csv) use seed 262501. The ideal computed mean has a residual of $7.9\times10^{-17}$. [Rounding that mean to zero](event-zero.csv) changes the subsequent random stream and gives 31 instead of 35 rotated failures. Both miss the target. The rerun is a sensitivity check, excluded from primary inference. [Prospective design](event-power.csv) uses the binomial CDF at the largest allowed failure count. With adverse positive bias of 0.0002 in the rotated channel, 600,000 fresh matched launches would give about 91.2% power for this decision. These are independent fixed designs, with no sequential retesting.

Calibrate the source and angular frame separately using reference spin tomography. Verify common rotations per rail and check completeness with independent preparation counts. The simulated bias allowance is conditional. A real bias above it, including direction errors, invalidates the stated coverage. Keep arrival times, all settings, and missing signs. Charging every missing matched sign as an error can give a conservative upper limit when an underlying nominal sign exists. A lost system with no prescribed binary output requires a new model. The local experiment has no distant setting. For the alternative singlet implementation retain both marginals across independently varied remote settings as in [26X](sphere.md#what-a-run-can-settle). No experimental data were collected.

[Reproduction commands](README.md#reproduction)
