# 78A · One mark out of three

[Index](README.md) · [Prior work and test design](threeports-protocol.md) · [Program](threeports.py) · [Data](threeports-data.csv) · [Integration](threeports-checks.csv) · [Mesh](threeports-mesh.csv) · [Sampling](threeports-samples.csv) · [Controls](threeports-controls.csv) · [Trials](threeports-trials.csv) · [Replay](README.md#replay)

**With two identical threshold counters, a suitable wave can light exactly one every time. With three, at least one trial in seven must go wrong if the mixer is chosen uniformly at random.** Here “wrong” means no mark or more than one. Count all trials. The bound requires no power meter and no limit on how bright a pulse can be.

Picture the three fractions of the action as distances from the sides of a triangle, in units of the triangle's height. Each corner puts everything at one output. For a wave of one shape, the random mixer picks a point uniformly in this triangle. A high threshold leaves a blank region around the center. Lower it and two lamps start responding together. The best compromise gives one mark with probability **6/7**.

![At a threshold of three sevenths, the three blue regions have exactly one mark, the orange ones two, and the gray center none. Unresolved shapes can give different curves under the same mixer.](threeports.png)

More complicated waves can contain many different pulse shapes. Their points usually crowd the middle. The key step is to represent their distribution as a mixture of uniformly filled triangles with their corners cut off. No such cut improves the best compromise.

## What exactly is being tested?

Prepare any three complex incoming paths, with arbitrary square-integrable internal waveforms $f_i$ in a common space. Their positive semidefinite coherence matrix $A$ has entries $A_{ij}=\int f_i\overline{f_j}$, including sums over unresolved channels. Its trace is the total action in the gate. Pick an independent Haar-uniform complex unitary $U$ on the paths **after** this input is fixed. The same matrix must act on all the internal modes. The three incident actions are
$$
 x_i=(UAU^\dagger)_{ii}.
$$
Register at port $i$ precisely when $x_i\ge T$. Use any common $T>0$ chosen before the mixer. The inputs and common threshold can fluctuate together and depend on all earlier trials. Choosing a threshold requires an action scale. This argument does not derive one.

The new premise relative to [77Y](masklocal.md) is a definite threshold response in both directions. A receiver that may arbitrarily suppress a second mark has an escape. [77Z](priceofquiet.md) shows why even the stricter rule is insufficient for the original settings. Genuine changes of basis are essential.

## Proof

**1. One wave shape.** A Haar rotation of a fixed complex unit vector has uniform squared moduli on the simplex. For instance, normalize three independent circular Gaussians, whose squared moduli are independent exponentials before normalization. Write $t$ for the threshold as a fraction of the total. The probability that any specified $k$ of the components exceed $t$ is $(1-kt)_+^2$ by translating and scaling the triangle.

Only $1/3\le t\le1/2$ needs optimization. Below a third there must be at least one mark, so the sole-mark event grows with the threshold. Above a half two marks have zero probability, so the event shrinks. In the middle there are no triple marks with positive probability. The expected number of marks minus twice the probability of two marks gives
$$
 F(t)=3(1-t)^2-6(1-2t)^2=\frac67-21(t-3/7)^2 .
$$
At $t=3/7$ the exact probabilities of zero, one, two and three are $4/49,42/49,3/49,0$. For a unit threshold the total input is $7/3$ units. Two ports behave differently. Their fractions add to one, and a half threshold guarantees one mark except at exact equality, which has probability zero.

**2. Many wave shapes.** Subtract the smallest eigenvalue from the three readings and from $T$, then divide by the spectral range. This common affine transformation preserves threshold decisions. A scalar matrix gives three equal readings and never one mark. Otherwise the new spectrum is $1,b,0$ with $0\le b\le1$, and the threshold outside the open unit interval gives no single mark almost surely. At $b=0$ step 1 applies. At $b=1$ the readings are one minus the three uniform simplex shares, so the event asks for two shares above $1-T'$ with $T'$ the rescaled threshold. Its probability is $3[(2T'-1)_+^2-(3T'-2)_+^2]\le3/5$.

For $0<b<1$, use the [uniform interlacing theorem of Defosseux](threeports-protocol.md). Let $h,l$ be the ordered eigenvalues of the leading two-by-two minor. The variables $(h,l,x_1)$ are uniform on
$$
 1\ge h\ge b\ge l\ge0,\qquad h\ge x_1\ge l .
$$
Here $x_i$ now denote the rescaled diagonal entries. The other entries are $x_2=h+l-x_1$, $x_3=1+b-h-l$. The change from $(h,l,x_1)$ to $(h,x_1,x_2)$ has absolute Jacobian one. For fixed readings the available length in $h$ is
$$
 [\min(1,x_1+x_2)-\max(b,x_1+x_2-b,x_1,x_2)]_+
 =[\min(b,1-b,\min_i x_i,1-\max_i x_i)]_+ .
$$
This is the diagonal density up to a constant. Express the height as the integral of its horizontal slices. A slice at height $z$ with $0<z<\min(b,1-b)$ is uniform on $z\le x_i\le1-z$, $\sum x_i=1+b$. Transform to
$$
 y_i=\frac{x_i-z}{1+b-3z},\quad \sum y_i=1,\quad y_i\le 1-r,\quad r=\frac{b-z}{1+b-3z}\in[0,1/2].
$$
Thus the probability is an **area-weighted** average of probabilities on these clipped triangles, each with its own transformed threshold. No claim that the slices have equal mass is needed.

**3. Why clipping cannot help.** Work on a single clipped triangle, using $t$ for its own threshold. The earlier monotonicity argument again reduces to $1/3\le t\le1/2$. Each removed corner has relative area $r^2$. In it the large coordinate passes, and each other coordinate passes on a piece of relative area $(r-t)_+^2$. These two pieces have disjoint interiors. The clipped probability is therefore
$$
 F_r(t)=\frac{F(t)-3r^2+6(r-t)_+^2}{1-3r^2}.
$$
Since $r\le1/2$, we have $r-3/7\le r/7$, hence
$$
 6(r-t)_+^2\le 12r^2/49+12(t-3/7)^2
 \le (3/7)r^2+21(t-3/7)^2.
$$
Substitution gives $F_r(t)\le6/7$, strictly for $r>0$. Averaging proves the bound for every spectrum. Equality is possible with one exceptional high eigenvalue and two equal low ones, and the threshold three sevenths of the way from low to high. Adding a common background merely shifts the level. The derivation uses ordinary geometry of intensities.

## An experiment and its failure modes

Use one photon in any three-path state, any fixed common angular frequency, lossless mixing and identical .95 end-to-end efficiency. Unitary evolution preserves the one-photon sector. With no dark events the unconditional probabilities are .05 for blank, .95 for one and zero for coincidences. For a pure path state $\psi$ the probability of a mark at $i$ conditional on the chosen mixer is $.95|(U\psi)_i|^2$. The test needs only the number of reports in the gate.

Under a conditional ceiling of .015 harmful events per launch, the wave ceiling becomes $6/7+.015=.872142857\ldots$ and the photon floor .935. **Reject the identical threshold model at 1,437 or more sole marks out of 1,600 scheduled attempts.** [Binomial tails](threeports-trials.csv) give sampling risk below .000785 plus .001 joint calibration risk and conditional power above .99999998. The [conditional argument](blankchoice.md) permits history dependence with fresh choices. [77Z](priceofquiet.md) adds no statistical decision. Adding this decision to 77S–Y gives total allocated risk at most .016 if all are run.

Independent calibration would have to cover common action thresholds, the mixer distribution on all admitted modes, source quality, loss, recovery, dark and spurious reports, cross talk, clipping, multiphoton contamination and gate assignment. No silent trials are removed. The .95 is a parameter of the reference and cannot be assumed for an uncharacterized instrument. A real randomizer with a finite catalog needs a separate uniform error bound. A discrete distribution is not Haar just because it preserves the mean.

**Specific failures.** For a matrix equal to the identity, thresholds .99, 1.01 and 1.01 give exactly one report at every setting. The absolute offsets could be made arbitrarily small. A receiver comparing all three and allowing only the largest to report can do the same without a fixed privileged port. Thus neither nominal matching nor a shared threshold scale by itself suffices in a laboratory. The result tests the whole decision rule, not quantization of action or all classical models.

## Reproduction

Run **python3 LocalExchange/threeports.py** in the [replay environment](README.md#replay), seed 78001. [Layer integration](threeports-data.csv) uses inclusion and exclusion of all threshold and upper faces. Independently, the program integrates lengths in $x_1$ directly over $(l,h)$ without the diagonal density. An initial single midpoint in $h$ gave .375 instead of .5 at $b=T'=.5$ because the inner integral is piecewise quadratic. Two Gauss nodes per piece fixed the discrepancy. [520 comparisons](threeports-checks.csv) now agree within $10^{-8}$ including nearly degenerate spectra. The [321-by-321 parameter mesh](threeports-mesh.csv) peaked .00000419 below the analytic optimum.

[262,144 complex matrix draws](threeports-samples.csv) from Gaussian QR at the optimum gave .85635 versus .85714, with sampling standard error .00068. Other spectra share the same random bases and are diagnostics. [Broken controls](threeports-controls.csv) use two ports, unequal thresholds, equality and zero input. Monte Carlo verifies the decision tails separately. No physical data were used.

**Assessment.** The triangle explains an obstruction without a brightness limit. Ordinary quantum mechanics gives the reference in one step by preserving photon number. Next ask whether counting empty and double gates separately can keep the experiment informative below 85.7% efficiency.
