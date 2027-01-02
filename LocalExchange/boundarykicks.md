# 69M · Counting the states a boundary must retain

[Index](README.md) · [Prior work and test design](boundarykicks-protocol.md) · [Program](boundarykicks.py) · [Data](boundarykicks-data.csv) · [Checks](boundarykicks-checks.csv) · [Controls](boundarykicks-controls.csv) · [Uniform](boundarykicks-uniform.csv) · [Trials](boundarykicks-trials.csv) · [Replay](README.md#replay)

**To count what a boundary must remember, turn the phase by several different amounts and keep the alternatives coherent.** If the wave carries one fixed charge, a control register picks up one phase pattern. Two distinct charges usually make two patterns. A boundary that preserves every superposition of those alternatives must have room for both. A camera that sees only which optical label was used could give exactly the same picture in both cases.

For a practical version, prepare a register in an equal superposition of 64 settings, rotate the high-frequency system by the chosen number of equal steps and measure only the register. Test whether its state lies in a fixed two-dimensional subspace. In a known band of half a cycle per step, register rejection of 0.1% guarantees that two intervals of width 1/32 cycle together contain at least **99.79%** of the high charge law. Their locations need not be known. Combine with [69L](finiteoctave.md) to ask how sharply the low charge is fixed.

![A pair of close levels can look almost identical. Register rejection and the sign error constrain each other if the low input is spread out](boundarykicks.png)

## What counts as a boundary?

Use one pure high branch H. Let Q be a proposed additive conserved charge, in units giving one cycle of phase per kick per unit. A kick acts as $U=\exp(2\pi iQ)$. A faithful boundary here is a **single linear isometry on the span of the rotated states**, or equivalently a pure vector model reproducing their entire complex Gram matrix. This is a requirement on a physical encoding. It does not follow from being able to calculate the visible optical probabilities.

For arbitrary real kicks the dimension of that span equals the number of distinct occupied charge levels if finite, and is infinite otherwise. Indeed the spectral representation maps the orbit to exponentials in $L^2(P)$ for the charge law P. Any finite set of distinct support points can be distinguished by choosing a step with distinct phases on that set. A polynomial vanishing almost everywhere on the phase law vanishes on its support by continuity. The Vandermonde matrix on those points has full rank. Conversely, one spectral projection of H per occupied level spans the orbit for a finite spectrum. Degeneracies contribute one vector apiece.

For just M successive integer kicks the count is capped at M and is taken modulo one charge unit. With a known band shorter than one cycle and boundary dimension $D<M$, exact coherent representation therefore forces at most D levels. This exact rank argument is [prior work](boundarykicks-protocol.md). A two-dimensional *subspace* can still contain a continuum of rays. For a mixed preparation, apply the count to the orbit of a common purification when claiming a pure encoding. A bound on one subsystem of that purification needs further assumptions.

## One projection at finite resolution

The controlled pure state is $M^{-1/2}\sum_{j=0}^{M-1}|j\rangle U^j|H\rangle$. Its register density is

$$
R=\int v(x)v(x)^\dagger\,dP(x),\qquad
v_j(x)=e^{2\pi i jx}/\sqrt M.
$$

The same R arises for a mixed target or a classical random charge that shifts all register phases consistently. Measure a fixed projector B of rank D and write $r=1-\operatorname{tr}(BR)$. Training B on separate data is allowed. The smallest possible r is the sum of all but the largest D eigenvalues of R. Equivalently this is the least squared norm discarded by projecting the target orbit into D dimensions, averaged over the M kicks. Both reduced states have the same nonzero eigenvalues by singular value decomposition. A D-dimensional approximate orbit representation with mean squared projection error at most r therefore suffices too.

**Claim.** Assume the high charge law is supported in a known interval of length at most $1/2$. For $0<w\le1/2$ and $\lambda=1-(1+1/w)/M>0$, some D closed intervals of width w together miss at most

$$
\tau=\min(1,r/\lambda)
$$

of the mass. There is no minimum spacing assumption on the charge itself. If an independently bounded fraction $\eta$ may lie outside the band, add $\eta$ before capping at one.

**First count separated points.** Write $e(x)=\|(I-B)v(x)\|^2$ and $f(x)=(1-e(x)/\lambda)_+$. For any k points of the band separated by more than w, the columns $v(x)$ have squared minimum singular value at least $\lambda$ by the [Selberg–Moitra bound](boundarykicks-protocol.md). The band makes the circular and ordinary distances agree. Thus their frame operator dominates $\lambda$ times the projector onto their span. Taking its trace against $I-B$ gives $\sum e(x)\ge\lambda(k-D)$. Apply this only to points with positive f. It follows that every such separated list has $\sum f(x)\le D$.

**Then convert fractional coverage into intervals.** At each x start a vertical segment at $b(x)$, the supremum of the f-sums of separated increasing lists ending strictly below $x-w$, including the empty list. Its top is $b(x)+f(x)\le D$. If $y>x+w$, then $b(y)\ge b(x)+f(x)$ by appending x. Use segments open at the bottom and closed at the top. The points hit by any one horizontal level therefore have diameter at most w and fit in one closed interval. The starting height is monotone and measurable, so this also works for continuous laws.

Draw $u$ uniformly in $(0,1)$ and use the D levels $u,u+1,\ldots,u+D-1$. Each segment has length at most one, hence is hit with probability exactly f. The expected hit mass inside the band is at least $1-\eta-r/\lambda$ because $\int e\,dP=r$. Some choice attains at least this mass. This proves the claim. On a known Fourier grid, distinct phase vectors are orthogonal. Keeping the D most probable values then misses exactly the optimized rejection r.

## Combined sign experiment

Keep all the [69L assumptions](finiteoctave.md), especially genuinely independent low charges and a sign reader conserving the total with no auxiliary reference. Use the **same** H in the sign comparison as in the register trial. Let h be the unconditional sign failure probability. For two identical lows, if every width-w low interval has mass at most .8, then any two such intervals miss at least .04 of the low sum. The sign comparison gives

$$
.2\le\sqrt{r/\lambda}+2\sqrt h ,
\qquad
\frac{r+h}{2}\ \ge\ \frac{.02}{1/\lambda+4}
$$

by the triangle inequality of 69L and Cauchy–Schwarz. This remains valid with uninformative sign guesses. It uses zero outside-band mass. For $M=64,w=1/32$, $\lambda=31/64$ and the minimum average failure is **0.32979%**. This rejects a broad low law given calibrated apparatus assumptions. It does not require us to know that nature has a two-dimensional boundary.

Randomly choose the two checks with equal probabilities on every fresh launch. Count every loss as failure. Calibrate the kick generator and range on standards, the rank and leakage of the fixed register projection on independent probes, and the isolation of the sign reader. Verify that the branch preparation is unchanged by the choice. Undetected reference coupling or folding of the spectrum is a structural failure outside a small bias budget. Extra loss .001 alone exceeds the near-ideal total error budget.

For the [single registered comparison](boundarykicks-protocol.md) use at most 28 failures in 20,000 trials. At absolute bias .0003 toward passing, the null risk is at most $3.22\times10^{-6}$. For the .00045 alternative plus adverse bias the miss risk is .000857. [Binomial tails and 40,000 simulated batches per case](boundarykicks-trials.csv) agree on mean rates within five standard errors. The risks are computed from the tails. All variants below are diagnostics.

## What defeated the test?

* [Aliasing](boundarykicks-controls.csv). Take a low that is 0 or 1, each with probability half. Give H the independent sum law on 0, 1 and 2. Every integer kick is identical on these levels. Both checks can be perfect. The band assumption fails.
* [Hidden partner](boundarykicks-controls.csv). Scale these values by 1/8. Pair every high level x with partner charge $1/4-x$. Kicking both sees just one value. Kicking the target alone resolves three. The compensator changes the generator. Equivalently use an individual partner $1/8-x$ for each low and match the total on H. Reading the joint total cannot identify the fluctuations of a part.
* [Near coincidence](boundarykicks-data.csv). Four distinct values in two tiny groups can pass a two-dimensional test almost perfectly. This establishes concentration only at the specified resolution.

[1,200 random laws](boundarykicks-checks.csv) passed the bound. The code evolves the controlled joint state and separately constructs the phase average. It checks interval optimization against exhaustive starts on small cases. A [continuous uniform law](boundarykicks-uniform.csv) tests midpoint quadrature against its exact sinc kernel. Seed 69013 and tolerance $10^{-9}$ for algebraic comparisons. No physical data.

**Decision.** The finite test replaces the unknown capacity assumption by a measurable projection and a known charge band. It still requires a selectively coupled probe and the ordinary quantum rules for reading that probe. An abstract entropy or geometric area alone gives no license to assume the coherent encoding. The next issue is whether the band can be eliminated.
