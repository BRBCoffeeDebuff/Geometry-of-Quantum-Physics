# 35O · Weighted smoothing and the minimum number of projected laws

[Guide](paths.md) · [Prior theorems and fixed tests](paths-protocol.md)

## What one path determines

Let $X=(X_1,\ldots,X_d)\ge0$ be the energy readings at a common operating point, in candidate units $a\omega$ for one frequency. Write $\lambda_i>0$ for the specified dimensionless wave actions, with $\mathbb E\sum_i X_i=\sum_i\lambda_i$. No individual means or count lattice are assumed. Use nonzero vectors $b\ge0$ of relative rates. Along the path at depth $u$, the amplitude magnitude of coordinate $i$ is $\sqrt{\lambda_i}\exp(-b_i u)$. Time shifts by phases $b_i\theta$ provide a second comparison. Both coordinates $u,\theta$ are dimensionless here, using one inverse angular frequency as the time unit. The squared speed of the time drawing in **either** direction is
$$
 W(u)=\sum_i b_i^2\lambda_i e^{-2b_i u}.
$$

On that path take an absolutely continuous joint square-root distribution $f_u$ as in [35N](ramp-proof.md), locally in $u$. Put $Y=b\cdot X$ and impose

$$
 \|\dot f_u\|^2\le W(u),\qquad
 \operatorname{Var}_u Y\le W(u),\qquad
 m(u)=\mathbb E_u Y\longrightarrow0.
$$

The endpoint condition concerns only active coordinates. The variance bound is a **clock-to-readout calibration**. The same common operating law is required at $u=0$ for every path. We do not require bounds between points on different paths, a Hamiltonian for all inputs, or a measurement of every correlation away from the common point. If all joint distributions are directly measured, one can of course characterize the initial table directly. The question is what the inequalities predict about it.

The [truncation argument](ramp-proof.md) gives $|m'|\le2W$. Thus $m(0)\le C(0)$ where $C(u)=\sum_i b_i\lambda_i e^{-2b_i u}$. Equality at zero forces $m=C$ along the path because $C'=-2W$. Also
$$
 \|\dot f_u+(Y-m)f_u\|^2\le 2W+m'
$$
so the derivative is $-(Y-m)f_u$ at equality. Integrate on $Y\le B$ where multiplication is bounded, then increase $B$ to infinity. This gives
$$
 dP_u=\frac{e^{-2uY}\,dP_0}{\mathbb E_0 e^{-2uY}},
 \qquad
 \mathbb E_0 e^{-2uY}
 =\exp\left(\sum_i\lambda_i(e^{-2b_i u}-1)\right). \tag{1}
$$

The transform determines exactly the law of $b\cdot N$ for independent Poisson variables $N_i$ of means $\lambda_i$. This is a projected law only. It follows at the level of probability distributions without assuming the spectral model of [33V](../ActionScale/spectrum-proof.md).

**Converse on the same paths.** If the initial law has the specified projected law, the normalized tilt in (1) constructs a joint distribution along the whole path. Its weighted mean, variance and squared speed are exactly $C,W,W$. Differentiation is justified by the finite moments of the projected law. Inactive coordinates can have a residual distribution. For positive rates the limit is the same all-zero point. Distinct nonproportional rate vectors produce paths meeting only at the initial point for finite depths. Proportional vectors give the same tilt with a change of parameter. At infinite depth paths with the same active set give the same conditioning on its zero reading. These constructions are consistent on their union. They do not claim realizability by a particular oscillator Hamiltonian.

For initial deficit $\epsilon=C(0)-m(0)$ the integrated squared residual is at most $\epsilon$ and $0\le C(u)-m(u)\le\epsilon$. As in 35N, differentiate $\mathbb E_u e^{-2(v-u)Y}$ on $0\le u\le v$ and solve **backward** from one at $v$. The inhomogeneous term has magnitude at most the norm of the residual. Thus if $L(v)$ is the right side of (1), the true transform is between $L(v)-\sqrt{v\epsilon}$ and $L(v)e^{2v\epsilon}+\sqrt{v\epsilon}$. Such control of a transform does not guarantee exact support or total variation recovery.

## Sufficient directions and minimality

Use $d\ge2$ individual directions $e_i$ and one strictly positive $b$ whose entries are linearly independent over the rationals. Such a vector is $(1,\alpha,\ldots,\alpha^{d-1})$ with $\alpha=2^{1/d}$ by Eisenstein's criterion. Each axial mean is at most $\lambda_i$. The single total calibration makes all of them equalities, and hence the mixed mean is saturated too. Each coordinate is therefore Poisson and $X$ lies in $\mathbb N_0^d$. On that countable set $b\cdot X$ is injective. The projected law fixes the joint law, by the known [Heppes comparison, Proposition 2.3](paths-protocol.md). In particular it equals the product law. If the lattice and weighted mean have already been established independently only the last path is needed. For $d=1$ only one path is required.

One can also use exclusively positive rates. Replace the axial rows with $I+\mathbf1\mathbf1^{\mathsf T}$. They sum to $(d+1)\mathbf1^{\mathsf T}$, so their mean inequalities all saturate and the original means follow by invertibility. Their projected supports force $X$ into a rational grid by rational inversion. The same $b$ separates all rational vectors.

**Why at most $d$ paths fail without a supplied grid.** Stack their rates in a matrix $B$. Start from the product Poisson law with full lattice support and preserve all individual means, even if they are supplied.

* If the rank is less than $d$, select an interior integer atom and split a little of its mass equally in two opposite nonzero directions along a small kernel vector. All projected laws are unchanged.
* For $d$ independent rows take $v=k\mathbf1$ and $w=v+\mathbf1$. Swap the first component of $Bv,Bw$, leaving the others unchanged. In the original coordinates the two new points are $v+h,w-h$ with $h=B^{-1}e_1(B\mathbf1)_1$. They are nonnegative for sufficiently large integer $k$, and differ from the original pair since every row sum is positive. Move equal small masses at the two old locations to the two new ones. This preserves the vector mean and every one-dimensional marginal of $BX$, yet changes the law. [Explicit swaps](paths-swaps.csv).

Equation (1) extends each false law along **all** selected paths, making these counterexamples to sufficiency of the path conditions. This is the familiar marginal-coupling ambiguity from [discrete projection tomography](paths-protocol.md) with the additional positivity, mean and trajectory checks. The minimum is for this class of one-direction tests. A simultaneous joint constraint or a nonlinear scan can carry different information.

## Why rational controls and finite resolution matter

In $d\ge2$ any finite list of rational directions has a nonzero integer kernel vector $v_j$ for each direction separately. Expand the Laurent polynomial $\prod_j(1-z^{v_j})$ and translate by a large monomial into the nonnegative lattice. It is nonzero. Summing its signed coefficients along each projected level cancels the paired terms from that factor. Include all axial directions to preserve means. Add a small enough multiple to the product law on the finite support of the polynomial. The result is a distinct probability law with every projected histogram unchanged. This is the established zero-line-sum construction of [Hajdu and Tijdeman](../ActionScale/ports-protocol.md).

The example at $b=(1,3/2)$ uses $(x-1)(y-1)(x^3-y^2)$. The [six-bin change](../ActionScale/ports-proof.md) is hidden instead at $b=(1,1)$, even along the full separate and equal-rate paths. Along the mixed $\sqrt2$ path, attempt the same tilt of that false model. At $u=.6$ its weighted variance exceeds the geometric bound by about .00908. Initially all the relevant means and variances agree. Intermediate preparations matter.

On a known lattice restricted to $0\le n_i\le K$ in two dimensions, two different scores $n_1+\sqrt2 n_2$ differ by at least $1/[(1+\sqrt2)K]$. Multiply the difference by its algebraic conjugate to obtain a nonzero integer. The [exact finite enumeration](paths-gaps.csv) gives .07107 at $K=8$. A sufficient resolution condition is $2(\delta+K|\Delta b_2|)$ less than the minimum gap for absolute score uncertainty $\delta$ and rate error $\Delta b_2$. The probability outside the box is at most the sum of the two Poisson tails, about .00001631 at $K=8$, if the **exact** marginals hold. On a known finite box one can also choose integer radix weights $1,K+1,\ldots,(K+1)^{d-1}$. Dynamic range then grows quickly. A rational instrument reading cannot certify exact irrationality, and a bound on low-lying line confusion needs separate gain and tail checks.

## Reproduction and laboratory test

Use one coherent input with mean two, calibrated vacuum auxiliary and a 70/30 passive split into equal-frequency modes. Ordinary quantum mechanics gives independent coherent outputs. A second state can encode the altered probabilities in the joint occupation basis. They are different preparations. This tests the information in a weighting prescription. It does not predict new physics in a known coherent source.

[Solver](paths.py) generates amplitudes by independent displacement matrices, alters the joint table, sums projected level sets and checks (1) at $u=.37$. [Increasing cutoffs](paths-data.csv) from 8 to 64 confirm the projected moments and transforms of matching paths to $10^{-9}$ at the largest. For these small grids the numerical bin key rounds to 11 decimal places, well inside the proven irrational gaps. [Path checks](paths-tilt.csv) compare second-order differences of the normalized square roots to the variance, including the one-sided endpoint. A step of $10^{-5}$ left a maximum squared-speed error of $1.23\times10^{-9}$ or less but exceeded $10^{-9}$. Halving the step passed that stricter threshold. No integration step or energy grid counts as a laboratory sample.

Use calibrated deposit readings $X_1,X_2$ from every fresh clocked launch. At $b=(1,\sqrt2)$ the fixed window $|b\cdot X-1|<.15$ selects $(1,0)$ in both specified models. Its probability changes from $1.4 e^{-2}=.1894694$ to .1694694. At the held-out ratio 3/2 this same window still selects $(1,0)$. A direct joint histogram is the simpler approach when both outputs are resolved. Check gain, window response, mode dependence, pileup, losses, dark events, timing, preparation fidelity and invalid reports independently. With .002 adverse absolute probability error, the [test](paths-test.csv) chooses the reference above .1794694, the six-bin variant otherwise. The table uses unrounded values. Hoeffding bounds the error for either law by .01 with 35,978 independent attempts. All other choices are diagnostics. No sample data were taken.
