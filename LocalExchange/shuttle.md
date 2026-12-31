# 63S · Moving a spectral pattern between two laboratories

[Index](README.md) · [Prior work and test design](shuttle-protocol.md) · [Program](shuttle.py) · [Data](shuttle-data.csv) · [Refinement](shuttle-steps.csv) · [Replay](README.md#replay)

Give two laboratories different pulses and let each laboratory use its own frequency meter. Put a pair of spectral peaks on the first pulse. Now put that pattern on the second instead. Add the reported frequencies in each run. Does the histogram change?

**Agreement for every such transfer, allowing arbitrary finite patterns, forces the first meter into the [one-parameter family](balancebias.md).** The second meter can be noisy and miss some pulses. Only one of its reference shapes is needed. But the two labs could share the same bias and pass this comparison perfectly.

![A common frequency bias passes, while a bias in only one meter moves the plateau by nearly ten percentage points](shuttle.png)

## Two separate meters and one reference shape

Use compactly supported spectral norm densities on the positive half-line. Let $A$ be any finite probability distribution of nonnegative shifts. The notation $A*P$ means one engineered pulse with a spectral **power profile** equal to the corresponding weighted sum of translates of $P$. It can be prepared as the square root of that density with a prescribed phase. A lottery that chooses a shift on each trial is a physically different preparation.

Let $F(P)$ be the first meter's probability law. Keep [63R's](balancebias.md) support equality and continuity from input $L^1$ on each fixed band to weak convergence of outputs. The second meter has just one base shape $g$. Write $H$ for the subprobability measure of its valid readings on $g$ and $H_A$ on $A*g$. Allow otherwise arbitrary responses with real-valued readings. Assume $H(\mathbb R)>0$. Require independent records, and compare their sums, with any invalid reading making a single invalid sum. Suppose
$$
F(A*P)*H=F(P)*H_A \qquad\text{for all }A,P. \tag{1}
$$
The left and right are unnormalized laws on the valid outcomes. This directly forces $H_A(\mathbb R)=H(\mathbb R)$. There is no third instrument and no assumption that the second one has the first meter's response function.

## What transfers with the pattern?

Take densities $p_j$ supported inside $[0,1/j]$. First-meter support makes $F(p_j)$ converge weakly to the atom at zero. The sequence $F(A*p_j)$ stays on a fixed compact set and hence has a convergent subsequence. Its limit $T(A)$ satisfies
$$
T(A)*H=H_A .
$$
This compactly supported probability is unique. The Fourier transform of $H$ is continuous and nonzero near zero, so it can be canceled there. The transforms of compact candidates are entire, hence equality near zero suffices. This argument allows long noise tails and arbitrary zeros of the reference transform away from the origin. It also shows convergence of the full sequence. Use (1) and cancel again to conclude
$$
F(A*P)=T(A)*F(P)
$$
for every physical $P$.

The supports of $F(A*p_j)$ shrink onto the finite shift set, so $T(A)$ has no other support. To exclude a missing point, take $P=p_j$ in the last equality for $1/j$ smaller than the spacing of distinct shifts. The full left support then requires every shift in $T(A)$. With a single shift this follows from normalization. Applying the same equality twice gives $T(A*B)=T(A)*T(B)$ by cancellation. The [Sandomirskiy–Tamuz theorem](shuttle-protocol.md) therefore fixes $T$ on every rational grid to the same normalized exponential tilt $T_\beta$. The slope agrees on all such grids by comparison at shifts 0 and 1.

Finally take any physical $P$ and approximate it weakly on one bounded band by rational-grid atomic laws $A_j$. For a fixed compact density $f$, $A_j*f\to P*f$ in $L^1$ as in [63R](balancebias.md). Thus
$$
F(P*f)=T_\beta(P)*F(f).
$$
Choose $f=p_k$ and let $k$ grow. The left converges to $F(P)$ by $L^1$ approximation and the right to $T_\beta(P)$ by support. Consequently
$$
F(P)=T_\beta(P),\qquad H_A=T_\beta(A)*H .
$$
The second identity follows from (1) by canceling the first compact probability factor. Its Fourier transform has isolated real zeros at most, so continuity covers those zeros even for noncompact reference laws. The identities also imply (1). No conclusion follows for unused second-lab shapes. A silent second meter would make (1) vacuous.

The slide of a pattern between arms is a strong experimental premise. We traded a universal sum law for a family of equalities on products, the ability to reach arbitrarily narrow low frequencies on the first side and full preparation control. The proof compares all frequency intervals, not just one histogram bin. It is a classification given exact agreement and supplies no uniform finite-error stability statement.

## Worked instrument and checks

Use the [fixed design](shuttle-protocol.md) with a rising triangular density on $[1,1+1/8]$ and a uniform reference on $[2,2+1/16]$. The doublet places weights 0.70 and 0.30 at shifts 0 and 1. Model 80% reference acceptance and independent uniform read noise of half-width $1/32$. The sum cut at 3.5 lies in a gap even with that noise.

| Rule | Valid sum below 3.5 with pattern on first | Same event with pattern on second | Invalid fractions |
|---|---:|---:|---:|
| Ordinary spectral counts | 0.56000 | 0.56000 | 0.20, 0.20 |
| Common tilt $\beta=\log2$ | 0.65882 | 0.65882 | 0.20, 0.20 |
| Tilt on first only | 0.65882 | 0.56000 | 0.20, 0.20 |
| Ordinary, reference efficiency falling by 0.2 per frequency unit above 2 | 0.555625 | 0.555625 | 0.20625, 0.26625 |

The last row illustrates why the invalid outcome must survive. For 20,000 independent pairs per assignment compare the valid-low and invalid fractions using every trial. A difference exceeding 0.05 with combined systematic bias at most 0.015 has family sampling risk at most $4e^{-20000(0.035)^2}$ by Hoeffding for two differences and a union bound. Calibrate pattern transfer, pulse independence, power resolution, clipping, drift, false records and timing recovery independently. Fixed noise need not be subtracted. A failure can indicate frequency-dependent loss or instability. This test is blind to a universal slope.

Run **python3 -B shuttle.py**. [Direct sum bins and convolution](shuttle-data.csv) agree within $10^{-8}$ on the small meshes. With the held-out overlapping comb unequal slopes can change the whole distribution by 0.00948 in total variation while **both** primary bins agree. The [smooth score refinement](shuttle-steps.csv) missed tolerance at 1,024 cells per reference width, changing by $1.26\times10^{-8}$. At 4,096 the change was below $8\times10^{-10}$. The difference between classical normalized power predictions and hypothetical count alternatives still requires independent input calibration. No experiment has been performed.

The common bias survives all these transfers. Does a second way of preparing the same spectral profile force it to vanish?
