# 35I · Consistency under arbitrary divisions and the price of a fractional power

[Read first](divide.md) · [Prior results and comparison](divide-protocol.md)

## Operational version of a known representation

For every positive vector of fractions $(p_i)$ summing to one there is a random subset $S$ of reporting cells. No joint experiment over incompatible splitter settings is postulated. For each subset $A$ suppose

$$
 \Pr(S\subseteq A)=F\left(\sum_{i\in A}p_i\right),\qquad F(1-)=F(1)=1 .
$$

This includes $F(0)=\Pr(S=\varnothing)$ and does not assert that reports are independent. A physical zero-weight output is assumed silent if included. The fractions have to be measured or supplied. In linear optics they are squared single-input gains. No derivation of that metric is implicit.

**Representation.** There is one unique distribution $(c_n)_{n\ge0}$ on the nonnegative integers with $F(x)=\sum c_n x^n$. Every subset law agrees with drawing $n$ from this distribution, independently allocating $n$ marks with probabilities $p_i$ and reporting the occupied cells. Here $0^0=1$.

This is the substance of the symmetric point process and absolute monotonicity results in the [literature screen](divide-protocol.md). The following finite-apparatus proof explains what the count refers to.

1. Nested sets give monotonicity. Requiring a report in each of two extra groups of sizes $h,k$ and no reports outside them and a base group of size $x$ gives
   $$
   F(x+h+k)-F(x+h)-F(x+k)+F(x)\ge0 .
   $$
   Zero-size groups may be omitted. Equal increments give midpoint convexity. Boundedness implies convexity and continuity in the interior by dyadic interpolation. More directly monotonicity sandwiches an intermediate value between dyadic approximants for the convexity inequality. Monotonicity and the chord from 0 to 1 give continuity at 0.
2. In an equal split into $m$ cells let $K_m=|S|$. Mask cells independently with retention $x$ using classical coins after readout. Condition first on the record and then on the mask. This gives the Bernstein polynomial identity
   $$
    \mathbb E x^{K_m}=\sum_{j=0}^m {m\choose j}x^j(1-x)^{m-j}F(j/m)\longrightarrow F(x).
   $$
   Indeed the fraction kept concentrates with variance $x(1-x)/m$. The two averages can be measured on the same launches. This equivalence needs no particle argument.
3. Along a diagonal subsequence every individual mass $\Pr(K_m=n)$ converges to some $c_n$. For fixed $x<1$, the tail above $n=L$ contributes at most $x^{L+1}$. Consequently $\sum c_n x^n=F(x)$ there. Taking $x\uparrow1$ gives total mass one. The power series determines the coefficients uniquely, so the whole sequence converges in law. This is convergence of distributions across settings. It makes no assignment to a launch under unperformed measurements.
4. Independent allocation conditional on $n$ now gives the specified containment probabilities for every group. They determine the full joint law by inclusion and exclusion. Conversely any such allocation supplies the symmetry. The count labels distinct marks in this representation. Multiplicities forced always to travel together are invisible.

Drop continuity at one and a missing mass $1-F(1-)$ can be assigned to a formal infinite count that lights every positive cell. An always-on array realizes the extreme. Drop unbounded subdivision and a fractional power may be consistent. Drop common grouping and even a measured continuum of individual attenuations need only fit some response law. For example a random threshold with cumulative distribution $x^{3/2}$ gives that acceptance curve using a continuously adjustable input. It need not give the required joint readings. Exponential survival in optical depth $-\log x$ permits every nonnegative real exponent.

For $m$ equal cells the exact distribution of reports is recovered by subset inversion in [the enumeration](divide-extend.csv). For the $3/2$ power at $m=3$ the probability of all three is $1-3(2/3)^{3/2}+3(1/3)^{3/2}$. The [coin check](divide-groups.csv) directly enumerates ordered allocations for 0 through 4 marks. Finite masking can differ from physical redivision. For two marks the difference is $x(1-x)/m$ because both can land on the same cell. Virtual splitting cannot manufacture extra physical resolution.

## Exact two-port distance

Let $0<x\le1/2$, $b=1-x$. Order the four outcomes as neither, weak only, strong only, both. For $1<\alpha<2$ the fractional rule gives $(0,x^\alpha,b^\alpha,1-x^\alpha-b^\alpha)$, a valid distribution. At integer $n>0$ substitute $n$ for $\alpha$. For vacuum only the first outcome occurs.

Write $D$ for strong only minus weak only in expectation. For an integer $n\ge1$, $D_n=b^n-x^n$ and $D_{n+1}-D_n=xb(x^{n-1}-b^{n-1})\le0$. The largest count value is $D_1=D_2=1-2x$. The fractional excess

$$
 g_\alpha(x)=b^\alpha-x^\alpha-(1-2x)
$$

is positive in the interior. Indeed $g_\alpha(0)=g_\alpha(1/2)=0$ and $g_\alpha''(x)=\alpha(\alpha-1)(b^{\alpha-2}-x^{\alpha-2})<0$. Total variation distance is at least $g_\alpha/2$ since the signed flag has range two. Mix singles with probability

$$
 \lambda=1-\frac{1-x^\alpha-b^\alpha}{2xb}
$$

and pairs otherwise. This is in $[0,1]$ since $x^2+b^2\le x^\alpha+b^\alpha\le1$. The mixture matches the neither and both probabilities, moving only $g_\alpha/2$ mass between the exclusive events. Thus the bound is attained. At an equal split the ordinary mixture fits exactly. The [linear programs](divide-data.csv) optimize all four errors over counts 0–256 including vacuum, $1/7$ and $2/9$ held out, tolerance $10^{-8}$. The analytic proof needs no cutoff.

For $\alpha=3/2$, the gap peaks at $\sqrt x+\sqrt b=4/3$, or $x_*=\frac12-2\sqrt2/9$. This selects the comparison before generating trial data. At this split the exact minimum total variation distance is .01309457. Varying the split and allowing a new mixture for every setting is a different optimization from using a single common law.

## Best common quiet curve

For any $k\ge1$ integer and $\alpha=k+\beta$, $0<\beta<1$, consider the adjacent-count candidate $P_\lambda(x)=\lambda x^k+(1-\lambda)x^{k+1}$. The error divided by $x^k(1-x)$ on the open interval is

$$
 \lambda-\frac{x^\beta-x}{1-x}.
$$

The ratio subtracted here increases strictly from 0 to $1-\beta$ by strict concavity of $x^\beta$ (the secant slope to 1 decreases). Between $\lambda=0$ and $1-\beta$ there is a unique choice equalizing the positive maximum and the magnitude of the negative minimum. This follows from continuity and strict increase of the error at every interior point. Both extrema are nonzero there and the positive one is at a smaller fraction $u$ than the negative one $v$.

**No other count law can improve it.** For any generating function $Q$ of an arbitrary count distribution,

$$
 \frac{Q(x)-P_\lambda(x)}{x^k(1-x)}
 =\sum_n c_n\frac{x^{n-k}-x}{1-x}-\lambda
$$

is nonincreasing in $x$. For $n<k$ each ratio is 1 plus a sum of decreasing negative powers, for $n=k,k+1$ it is 1 or 0, and above $k+1$ it is the negative of a sum of positive powers. To tie or improve the best error this expression must be nonpositive at $u$ and nonnegative at $v$. It must vanish at both. Strict decrease of every summand outside the two candidate counts forces their weights to vanish, and the remaining mixture must be the same. This proves uniqueness and controls the infinite tail.

At $3/2$, solve $\lambda+2(1-\lambda)y^2-3y/2=0$ with $y=\sqrt{x}$ for the two extrema. The [balanced errors](divide-uniform.csv) give $\lambda\simeq .389277254283$, $u\simeq .138769446$, $v\simeq .731940909$ and error .014086375314. A second solution by minimizing sampled absolute errors with HiGHS on 0–64 counts, 32 through 2,048 subdivisions, differs at the finest resolution by less than $3\times10^{-9}$. The plotted decimals are numerical. The proof of optimality uses the equal-error equation.

## A finite decision and its scope

Take independent pulses into one input, empty auxiliaries, common calibrated splitting at $x_*$ in all modes and a pair of threshold detectors. Use an externally clocked gate per pulse, a spacing exceeding measured recovery time, no postselection. Under the ordinary single-input passive number model each sector yields the same probabilities as independent allocations by expanding the output creation operator. Arbitrary photon mixtures are included. For equal independent efficiency one can thin the source count before the split. Unequal efficiencies alter the effective split and require calibration. A classical Poisson counter responding to a continuous wave with total mean $\mu$ gives $F(x)=e^{-\mu(1-x)}$ and obeys the same limit. The [controls](divide-controls.csv) include a single uniform threshold shared by the two local intensities. It saturates the signed bound while giving an incorrect joint silence rate for regrouping the two arms as one ideal threshold.

The signed score is in $[-1,1]$. With $g=g_{3/2}(x_*)$, $B=1-2x_*$ and total adverse expectation error $\epsilon=.002$, use

$$
 n=\left\lceil\frac{2\log(100)}{(g/2-\epsilon)^2}\right\rceil=74{,}827 .
$$

Reject the count bound above mean $B+g/2$. At or below that threshold reject the specified fractional alternative in the reverse comparison. Hoeffding bounds each directional error by .01 in the respective model, conditional on the systematic budget. Only the [predeclared contrast](divide-test.csv) decides. No draws were sampled. Check through ratios using independently metered light at the input spectrum, swap detectors, calibrate dark counts, cross-talk, jitter, losses and recovery separately and keep missing launches in the uncertainty budget. Split error alone shifts the null ceiling by twice the fraction error. Under the alternative the slope in magnitude is at most $3\sqrt{2}/2$. Include uncertainty in those calibrations in any experimental confidence statement.

At $x'=(1-b^{3/2}+x_*^{3/2})/2$ with $b=1-x_*$, choose the ordinary single/pair weight to match the double rate using denominator $2x'(1-x')$. It equals .3517407 and reproduces every outcome exactly. This is a device failure example. It contradicts neither the proved classification nor quantum mechanics.

## What remains undetermined

Any positive random energies can be attached to the reported marks with a suitable energy source. Even with a fixed total in a two-mark pulse one can assign each mark half the energy or split it randomly into complementary parts. Coincidences simply add them within a cell. All quiet probabilities are identical. The single-input quantum passive model also needs a complex rotation to connect these probabilities to interference. Conjugating it in [35H](pair-proof.md) leaves all threshold records intact. This theorem has removed a counting postulate for one class of records. It supplies neither the action scale nor a dynamical origin of the reports.
