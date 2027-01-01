# 82W · A qubit can pass the optical test

[Index](README.md) · [Prior work and test design](twokept-protocol.md) · [Program](twokept.py) · [Data](twokept-data.csv) · [Early counts](twokept-contributions.csv) · [Gate checks](twokept-checks.csv) · [Labels](twokept-labels.csv) · [Rotation search](twokept-fit.csv) · [Trials](twokept-trials.csv) · [Replay](README.md#replay)

A receiver that keeps only a qubit between the two halves can pass the original experiment's power target. With 256 reference photons on average it makes about **26.38 wrong exclusions per million**, compared with 17.46 for the best joint receiver. The gap of 8.92 is below our design tolerance of 20 per million.

But the same approach misses the tolerance at reference mean 64. It adds 102.61 errors per million. A second measurement design on the same stored qubit improves some of the worst cases. That matters because the [earlier impossibility proof](lastphoton.md) says only that perfect agreement is impossible. It places no useful price on losing one level of memory on these pulses.

![Wrong-exclusion errors against reference power for one qubit and the best joint receiver. Removing a final weighting makes common early counts costly.](twokept.png)

## A recipe that uses no future information

The sender chooses one of three equally spaced phases with equal probabilities. The signal of mean 0.5 and a same-frequency coherent reference of mean $R$ are each divided equally between early and late. Keep all launches. Report a phase to exclude. Reporting the true phase is an error. We keep the [82V assumptions](lastphoton.md) about number-conserving control, fresh local auxiliaries, arbitrary classical flags and no additional link between stages.

1. Read the total number arriving early across the two rails, preserving relative phase. If it already permits an error-free exclusion, finish. If zero or one arrives, store its occupied span directly.
2. Otherwise produce a three-valued classical flag and compress the three candidate columns to two coherent levels. The flag adjusts the relative weights of the three possible exclusions. The construction uses the early count and calibrated rail ratio alone.
3. When the late light arrives, read its total. If the combined photon count would have allowed the full receiver to exclude perfectly, the qubit receiver can too. Below that threshold use a weighted final measurement.

The simplification is to design the flag around the **boundary for perfect exclusion**. This boundary is fixed by the preparation. There is no need to predict the final count.

## Early operation

Write $p=\min(\mu,R)/(\mu+R)$, $\omega=e^{2\pi i/3}$, $z=1-p+p\omega$. Relabel the weaker rail and reverse phase labels if necessary. At fixed early number $n$ the three columns $S_n$ have unit diagonal Gram and cyclic entries $g=z^n$ on $01,12,20$. See [82U](referenceprice.md) for the binomial expansion. Each later count $m$ multiplies these entries by $z^m$. Perfect exclusion by the full receiver starts at $|z^{n+m}|\le1/2$.

For positive weights $W=(w_0,w_1,w_2)$ summing to three define
$$
 C(g,W)_{ii}=(3-w_i)/2,\qquad C(g,W)_{ij}=w_k g
$$
for a cyclic triple $(i,j,k)$, with adjoint entries on the reverse edges. Each $w_k$ refers to the pair surviving exclusion of $k$. Averaging the three cyclic rotations of $W$ recovers the original Gram. We need each matrix positive with rank at most two.

Take $n\ge2$ and $|g|>1/2$, with both rails occupied. Set
$$
 A=|g|^2-\tfrac14,\quad B=\tfrac12-|g|^2+2\Re(g^3),\qquad
 y=\frac{2A}{B+\sqrt{B^2-4A^2}},\qquad W=\frac{3(y,1,1)}{2+y}.
$$
The reciprocal of $y$ is the other design tested. Divide the matrix by $3/(2+y)$. Its first diagonal is one. Its Schur complement has equal diagonals $(1+y)/2-|g|^2$ and off-diagonal $yg-\bar g^2$. The determinant of this complement is
$$
 -A(1+y^2)+By .
$$
At $y=1$ it is positive, since $S_n$ has all three residues occupied. Thus $B>2A>0$. At the two roots the complement remains positive semidefinite by continuity from the positive interval between them. This gives the promised rank reduction. The formula avoids subtracting nearly equal roots.

For each rotated weight vector choose two-row columns $L$ with $L^\dagger L=C(g,W)/3$. The branch operator $K=L S_n^{-1}$ acts on the occupied early span. Summing $K^\dagger K$ over flags gives identity. All three branches are related by label shifts. They use only a qubit plus the ordinary flag and count. After the late total is read, the columns are tensor products on each hypothesis. Their Gram, with the factor $1/3$ temporarily removed, is **the same matrix** $G=C(z^{n+m},W)$. This is why the same early operation works for every ending.

## Two final meters

A desired table of amplitudes with Gram $G$ implements a final measurement by equality of Grams. Restore the factor $1/\sqrt3$ in amplitudes and cycle labels for the other flags. Consequently the overall conditional wrong-exclusion rate is the sum of squared erroneous entries of one unscaled table divided by three.

**Above the count threshold.** Write $u=z^{n+m}$ and $r=|u|\le1/2$. One row for each $k$ has zero there and the entries $\sqrt{w_k r}$ and $\sqrt{w_k r}\,u/r$ on the cyclic pair $ij$. For $r=0$ omit those rows. A further row supported on $i$ alone has squared weight $(1/2-r)(3-w_i)$. It must exclude a label different from $i$. These rows have Gram $G$ and give zero error. Conversely an error-free strategy below threshold would contradict the joint optimum. This proves retention of every perfectly excludable sector.

**Below the count threshold.** Put $D=\mathrm{diag}(\sqrt{w_i})$. Take a Hermitian square root $H$ of $DGD$ with the largest eigenvalue's root positive and both others negative. Use rows of $X=HD^{-1}$, row $i$ excluding $i$. This is a measurement because $X^\dagger X=G$. Changing the weights in this last step to one is a valid but much less accurate control. The signed choice agrees with the symmetric solution for uniform weights in the dim region. For general weights it is a trial meter. Its cost is $\sum_i|X_{ii}|^2/3$. The construction does not assume it is optimal.

## Numbers and a failed comparison

| Mean reference | Joint error per million | Qubit, primary root | Reciprocal root | Primary power |
|---:|---:|---:|---:|---:|
| 64 | 274.08 | 376.69 | 373.52 | 66.74% |
| 128 | 79.63 | 115.19 | 114.35 | 93.73% |
| 256 | 17.46 | 26.38 | 26.23 | 99.12% |

The two-level optimum lies between the joint error and the better attained value. The smaller-root design was fixed as primary. Both constructions miss the 20-per-million gap target at 64 and 128. At 256, changing the early fraction from one half to three quarters raises the primary cost to 66.13 per million. The weaker signal of mean 0.25 at reference 64 also misses by a wide margin. Neither good agreement nor the existence of an exact gap extends automatically to useful relative precision. The 8.92 extra errors at 256 amount to a 51% increase over a small baseline.

For the [original test](pulsecut.md), reject classical-only transfer at at most one wrong or missing report in 2,992 independent randomized launches. Use the same independently checked absolute calibration allowance of 0.000020 per rate. It is applied in the adverse direction **after** computing the device's actual predicted error. The 20-per-million comparison to the optimum is a separate engineering target. The one-sided size remains below 1% at the separate-reading bound. [Exact powers and 30,000 repetitions](twokept-trials.csv) show that 99% power survives at 256. This test has no claim to distinguish a qubit from three levels. Calibrate source purity, rail ratio, relative phase and timing, confirm the memory and classical flag are the only link and bound missed gates. These calculations assume arbitrary invariant operations within each fixed-number space. No suitable laboratory implementation or calibration has been demonstrated here.

## Replay and controls

Run `python3 LocalExchange/twokept.py` in the [recorded environment](README.md#replay), seed 82023. The main sum uses the two independent Poisson totals and matrix eigenvalues, with the single-total formula for the joint comparator. All omitted probability bounds are below $10^{-11}$. The [gate calculation](twokept-checks.csv) builds the input amplitudes by separate Bernoulli updates. It constructs the local Kraus matrices, propagates all flags and tensor products, completes the measurement off support and checks the output records. At 64 it explicitly handles 5,100 count pairs before early stopping or tail truncation. The measured probabilities are compared on physical inputs. The dephased control in the chosen storage basis gives 14.51% error.

* The first implementation gave 2.87% error because a singleton output could name its only possible label as the excluded one. [Both assignments](twokept-labels.csv) are retained. The corrected direct and Gram scores agree within $10^{-8}$.
* Taking square roots of roundoff on a zero eigenvalue caused a $1.57\times10^{-8}$ disagreement at 256. Keep the known rank for empty endings and one-photon inputs. The [raw and corrected results](twokept-checks.csv) retain the original failure. Unweighted final readout at 64 gives 1.75% errors.
* The [independent search](twokept-fit.csv) rotates final rows by an exponential of a skew Hermitian matrix. All 16 first fits missed the stopping criterion using forward differences. Three-point differences and a gradient threshold of $10^{-8}$ completed all 16. At 25 photons in each portion and reference mean 64, this lowered the smaller-root conditional error from 0.003373 to 0.002534, close to the joint 0.002511. A numerical fit gives an attainable score, without proving optimality.

**Decision.** Geometry reduced one part of the problem to a quadratic with reciprocal roots. It also exposed a failed premise. Preserving the perfect-exclusion boundary does not optimize the cost on dimmer sectors. Next test whether the best later measurement can be obtained from a single adjustable weight, with an independent certificate. This is a refinement of ordinary quantum measurement theory. The event law and the action unit remain inputs.
