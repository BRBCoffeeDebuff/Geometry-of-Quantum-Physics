# 76L · The exact range of repeated labels

[Index](README.md) · [Prior work and test design](repeatrange-protocol.md) · [Program](repeatrange.py) · [Data](repeatrange-data.csv) · [Random bases](repeatrange-scan.csv) · [Controls](repeatrange-controls.csv) · [Trials](repeatrange-trials.csv) · [Replay](README.md#replay)

Suppose 60% of the signal reaches the minus exit when we compare two three-label operations. Now apply the two measurements in sequence on fresh preparations. How often can the answers agree?

**Between 4% and 20%** if both use the same sharp projective operations in the two experiments. Every intermediate value is possible. With perfect interference calibration this is a precise interval even though we missed [the maximum of two thirds](reflectedbins.md). A hidden phase can give a 60% minus reading and 100% repetition. A small amount of unsharpness can also invalidate the interval.

![Exact three-label repetition range and disks of possible complex overlap for two, three and five labels](repeatrange.png)

The blue points are simulated choices of measurements. The filled area contains every allowed combination. The orange segment marks the example.

## Observables and exact region

Use two projective resolutions $P_i,Q_i$ with the same $d\ge2$ labels on an otherwise unrestricted finite system. The amplitudes attached to a common label register must be exactly these projectors. The unnormalized branch of a sequence with first label $i$ and second label $j$ is $Q_jP_i\psi$. The preparation $\psi$ may purify a mixed state. Include all labels and use no selection. Fix the relative phase of both paths independently.

Set $a=(P_i\psi)_i$, $b=(Q_i\psi)_i$, $g=\langle b,a\rangle$ with inner product linear in the second entry. The minus fraction is $h=\|a-b\|^2/4=(1-\operatorname{Re}g)/2$. Replacing $b$ by $ib$ gives $(1-\operatorname{Im}g)/2$. The repetition probability is $r=\sum_i\|Q_iP_i\psi\|^2$. These are dimensionless. The complex overlap is the diagonal sum of the corresponding Kirkwood–Dirac table up to the ordering convention.

For $d\ge3$ the full region is

$$
 \boxed{|g|^2\le r\le 1-\frac{2}{d}(1-\operatorname{Re}g)}.
$$

For $d=2$ only the upper surface $r=\operatorname{Re}g$ survives, still with $|g|^2\le r$. In either case the possible $g$ form the closed disk $|g-1/d|\le1-1/d$. With only $h$ observed use $0\le h\le1-1/d$ and, for $d\ge3$,

$$
 (1-2h)^2\le r\le1-4h/d .
$$

**Necessity.** In each final label $j$ put $x_{ji}=Q_jP_i\psi$, $s_j=\sum_i x_{ji}=Q_j\psi$ and $z_j=x_{jj}$. In the direct sum over $j$, $\|s\|=1$, $\|z\|^2=r$, $\langle s,z\rangle=g$. Cauchy–Schwarz gives the lower bound. There are $d-1$ other histories per final label. Therefore

$$
 1+r-2\operatorname{Re}g
 =\sum_j\bigg\|\sum_{i\ne j}x_{ji}\bigg\|^2
 \le(d-1)(1-r).
$$

This gives the upper bound and is automatically an equality for binary labels. The loss in this inequality is exactly $d-1$ times the squared deviations of the off-diagonal histories from their row averages. The disk follows by completing a square. Only the identification of $s$ and $g$ needed the projection rules.

**Sufficiency.** Start with the coordinate basis and the uniform unit vector in $d$ dimensions. Choose the second basis as the columns of a unitary $V$ diagonal in the discrete Fourier basis, with eigenvalue 1 on the uniform direction. All diagonal entries of $V$ are its mean eigenvalue. Set that mean to $\overline g$. Then the overlap is $g$ and $r=|g|^2$, as follows by taking overlaps of the two bases. For $d\ge3$ the other $d-1$ unit phases can realize any sum of modulus at most $d-1$. Two phases fill the radius-two disk. Adding another unit circle to a disk of radius at least one fills the disk of radius one larger, by choosing the added direction parallel to the desired vector. This proves attainability of the lower boundary.

For any $d\ge2$, points on the circumference use identical other phases and attain both bounds. A convex mixture of two opposite points on a diameter realizes any given $g$ on the upper surface, since that surface is affine. Mix this construction with the lower example at fixed $g$ to obtain the full interval for $d\ge3$. All mixtures can be implemented using orthogonal direct sums with a pure superposition of the sectors. Restricting the Hilbert dimension may constrain such mixtures. The in-phase interval follows by taking $g$ real. At $h=1-1/d$ both bounds give $(1-2/d)^2$ as required by [76K](reflectedbins.md).

## The extension to unsharp operations fails in both directions

At $A_i=B_i=I/\sqrt d$ the two operations are identical and $h=0$, yet $r=1/d$. This defeats the lower bound. A less obvious example also defeats the upper bound with **only the second operation unsharp**.

Take a direct sum of two three-dimensional systems, each with initial uniform vector and equal coherent sector amplitudes. Use the coordinate projectors $P$ first. On the first sector let $Q$ be the reflected basis from [76K](reflectedbins.md), with columns $w_i$. On the second use the coordinate basis $e_i$. The starting point has $g=1/3$ and $r=5/9$, on the upper line. Put $L=|u\rangle\langle u|$ where $u=(w_2\oplus-2e_2)/\sqrt5$. This is a subprojection of $Q_2$. Replace the second measurement amplitudes by

$$
 B_1=Q_1+\sqrt t L,\quad B_2=Q_2+(\sqrt{1-t}-1)L,\quad B_3=Q_3 .
$$

They are positive with squared sum $I$ for $0\le t\le1$. Using $\langle u,\psi\rangle=-1/\sqrt{30}$ and $\sqrt{30}\langle u,P_i\psi\rangle=(2/3,-7/3,2/3)_i$ gives

$$
 g=\frac13+\frac{-2\sqrt t+7(\sqrt{1-t}-1)}{90},\qquad
 r=\frac59-\frac t6 .
$$

The upper limit falls on the scale $\sqrt t$ and repetition falls only on the scale $t$. At $t=.001$ the excess over the sharp upper bound is .000328. The general positive-operation estimate in 76K still applies. This counterexample shows why calibrating only the probabilities of the labels is inadequate.

## Tests and scope

Run **python3 repeatrange.py** with seed 76012. [Five hundred constructions](repeatrange-data.csv) cover interior points, edges, both phases and the binary exception. A [separate scan](repeatrange-scan.csv) uses 750 real and complex basis pairs, mixed preparations and repeated eigenspaces. Direct couplers, sequential density matrices and the exact squared-deviation identity agree within $10^{-9}$. [Controls](repeatrange-controls.csv) include unsharp operations, an extra unitary after each label and a phase bias. The phase imitation passes the in-phase comparison but its imaginary part places it outside the allowed disk. A random mixture of opposite phase errors can cancel that extra signature while preserving the faulty repetition.

**Primary experiment.** Use three labels and fix the first comparison at the intended $h=.60$. Independent preparations and a random choice of arrangement give 600 interference and 600 sequential attempts. For each proportion use $b=.01+\sqrt{\log(1000)/1200}$. Put $h_-=\hat h-b$ and $r_-=\hat r-b$. Reject on $h_->2/3$ or $r_->1-4h_-/3$. This rule tests the upper constraint only. Independently check coupler phase, mode registration, state update, baseline, timing and missed events. Require absolute systematic error at most .01 on each probability jointly except with probability .001. The two one-sided sampling risks add at most .002. No exploratory phase or dimension variant enters the primary decision.

With these allowances [20,000 campaigns per control](repeatrange-trials.csv) rejected every phase imitation even at adverse biases, and none of the three valid controls. Independent binomial sums give rejection below $10^{-8}$ for the specified adverse null. With imitation probabilities .59 and .99, observed proportions at least .50 and .90 suffice to reject. Hoeffding bounds then guarantee power above 99% conditional on calibration. At these trial counts the broader 76K rule rejected none of the imitations. The gain comes from stronger apparatus knowledge. It is lost when a measurement is unsharp.

**Assessment.** The two inequalities are elementary geometry in a space of histories, equivalent to the conventional sum of branch amplitudes. They predict an accessible range under the projection rule. They say nothing about fixed energy per event, physical travel through an extra dimension or selection of one history. The next test should observe the coherent sums of the histories directly so the projection rule need not be used to infer them.
