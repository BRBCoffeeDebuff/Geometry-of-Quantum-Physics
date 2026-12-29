# 40H · Reproduction and an observable stock test

[Reader](accuracy.md) · [Proof](accuracy-proof.md) · [Protocol](accuracy-protocol.md) · [Replay](README.md#replay)

## A finite experiment without complete process reconstruction

Use the calibrated zero, one and split-photon inputs of the proof. The reference arm bypasses the apparatus. Before the final measurement undo the splitter with a calibrated phase. The dark event requires one photon in the destructive output and zero in the other. Use photon-number resolving counters and the whole sample, including no detection, losses and multiphoton records. A threshold click alone cannot substitute for the projector. Fix one mode and fresh independent supplies. The apparatus is closed under total occupation during the tested interaction. All additional drives exchanging that charge count in its starting supply.

Test the claim $\mathbb E B\le0.18$. The four simultaneous inequalities $P<0.052$, $U>0.09$, $L>0.045$, $D<0.0009$ are incompatible with this claim. Indeed $s\le0.18$ and the [row bound](accuracy-proof.md#2-four-measurements-suffice-for-the-lower-bound) gives
$$
D\ge G(0.18;0.052,0.09,0.045)>0.000993.
$$
The ideal $t=0.05$ values are 0.048771, 0.093954, 0.047561 and 0.00059452. This tests a stock claim. It does not certify the whole channel from four probabilities.

Randomly interleave 300,000 vacuum launches, 300,000 one-photon launches and 500,000 split-photon launches. Use the following single predeclared rule, requiring all four cuts.

|Record|Cut|Maximum absolute systematic bias|
|---|---:|---:|
|At least one on vacuum|At most 15,178|0.0005|
|At least two on input one|At least 27,504|0.0005|
|Zero on input one|At least 13,907|0.0005|
|Dark event with one total on split input|At most 378|0.00005|

The [binomial calculation](accuracy-test.csv) sums four one-sided error bounds at the worst shifts. Under independent launches the size is below 0.0481 and the summed miss bound at the ideal comparison is below 0.0356. The two statistics obtained on the same one-photon launches need no independence from one another. Calibrate the actual initial supply, conservation, source and path purity, phase drift, inadvertent motion of the reference, number resolution, response times, dead time, false signals and missed modes independently. Loss can make a multiphoton state look like the dark event. If bias limits cannot be guaranteed or are statistical, redesign the cuts and error allocation before using data. Nothing was measured here.

## Numerical checks and failures

Run [accuracy.py](accuracy.py) and [accuracy_plot.py](accuracy_plot.py) per the replay with Python 3.12.14, SciPy 1.17.0, NumPy 2.3.5 and Matplotlib 3.10.8. No random samples. The [table](accuracy-data.csv) reports the finite lower bound on nonempty starts, a sufficient nonempty probability and its actual mean stock. In the exact rows the known minimum mean is in the exact column. An entry in the lower column is allowed to be weaker. Inversion uses 80 bisections, limited by floating point. At zero error evaluate the minimum of the dark probability analytically to avoid an ill-conditioned double root. For small differences use the determinant of the two no-change vectors divided by the sum of the two cross products to avoid subtracting close square roots. The [curve](accuracy-curve.csv) compares finite bounds with the limiting profile. The analytic inequalities carry the proof. Table entries are numerical values.

The [independent propagation](accuracy-grid.csv) exponentiates a truncated oscillator separately at every angle. It compares this channel with a sum over conserving stock and shift tags using the analytic column amplitudes, building the residual no-change amplitudes separately in each row. The finite construction assigns the retained upward shifts total mass $s$. On each of 18 reference states with varying populations and reference overlaps the code diagonalizes the output difference directly and checks its trace distance. It also checks both dark probabilities and the controller mean. With six levels and four angles the maximum absolute discrepancy was 0.01092. With 32 angles at six levels it was below $4.7\,10^{-6}$. At fourteen levels and eight angles it was still about $4.8\,10^{-6}$. With fourteen levels and 32 angles or 22 levels and 64 angles the largest discrepancy was below $9\,10^{-16}$. The comparison includes both held-out strengths. Exact displacement columns have Poisson times polynomial tails as in [40G](anglecost-check.md). These checks do not certify roundoff, and no integration time step or statistical precision is implied.

**Two unsuccessful shortcuts.** At $t=0.05$ and $\epsilon=t^2/16$, supplying just the number-only minimum via the endpoint of the construction gives error 0.01086. The tolerance is 0.00015625. Alternatively toss a coin between the exact implementation at minimum cost and doing nothing, with its probability set to match the constructed mean 0.32358. Input one alone gives a variation distance at least 0.05637, from the probability of any departure from one. An apparatus that erases input coherence completely fails even in the zero-strength limit on the split photon. A controller that keeps coherent alternatives aligned in each charge row works better. No step here accounts for the origin of a single measurement result.
