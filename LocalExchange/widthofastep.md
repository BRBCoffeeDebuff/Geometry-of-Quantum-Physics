# 82E · How wide can an action step be?

[Index](README.md) · [Prior work and test design](widthofastep-protocol.md) · [Program](widthofastep.py) · [Data](widthofastep-data.csv) · [Intervals](widthofastep-intervals.csv) · [Bounds](widthofastep-allocation.csv) · [Controls](widthofastep-controls.csv) · [Trials](widthofastep-trials.csv) · [Replay](README.md#replay)

How accurately could two paths tell us that action comes in equal steps? Suppose their histograms differ by at most one thousandth of the input in mean transport distance. Allow the noise per unit of input to rise by half a percent as we increase the amount. If the [reference splitter](oneturntwice.md) has any genuinely noisy preparation, the smallest pieces must lie in a range **less than 0.83% wide** relative to the bottom of that range.

That leaves much more uncertainty in *where* the pieces go. At three steps the bound below allows a 4.17 percentage point error for any event defined on whole levels. At six steps it allows 26.28 points. The gap between the two claims matters.

![Allowed widths of action bands and two upper bounds on errors in assignment probabilities](widthofastep.png)

## Uniform premises

Keep lossless addition, closure of the sharp input class under both outputs and fresh scalar reuse from [82C](oneturntwice.md). For input $x$ write $A$ for direct diversion, $R=x-A$ and $B$ for the twice transmitted amount. Let $g(x)=\operatorname{Var}(A\mid x)/x$. Require at every accessible positive input

$$
 W_1(\mathcal L(A\mid x),\mathcal L(B\mid x))\le\epsilon x,\qquad
 g(y)\le(1+\eta)g(x)\quad(y\ge x).
$$

$W_1$ is the least mean absolute difference over pairings with the two given laws. These are distributional assumptions. Exact closure and scalar reuse are **still** required. An actual cascade with memory must instead be checked against the independently prepared mixture. This theorem handles neither a misidentified input class nor an arbitrary absolute measurement floor.

### Mean and bands

Write $q=(\sqrt5-1)/2,p=1-q$, $P$ for transmission and $e(x)=x$. Use the function norm $\sup_{x>0}|f(x)|/x$ with $f(0)=0$. Positivity and $R\le x$ give $\|P\|\le1$. The hypothesis gives $\|(P^2+P-I)e\|\le\epsilon$ by comparing means. Factor the operator as $(P+I/q)(P-qI)$. The first factor has inverse of norm at most $1/(1/q-1)=1/q$ by the geometric series. Hence

$$
 |EA/x-p|\le\delta=\epsilon/q.
$$

Assume $0<p-\delta<p+\delta<1/2$ for the positive errors below. Define $h_\pm=(p\pm\delta)(q\mp\delta)$, $G=(1+\eta)h_+$ and $C=G/h_-<2$. The mean and variance bound imply $g(x)\le h_+x$. If $g(x_*)>0$, the infimum $d$ of positive accessible amounts is at least $g(x_*)/G>0$ by noise ordering. For any input strictly above $d$ take accessible smaller amounts tending to $d$. Thus $g(x)\le Gd$ everywhere, including at $d$ if attained.

Call an amount terminal if it never splits into two positive outputs. At any such amount $g(x)\ge h_-x$. Therefore all terminal amounts lie in $[d,Cd]$. All amounts below $2d$ must be terminal. Every other amount has a possible split into two positive accessible children. Induct on $\lfloor x/d\rfloor$ to find a finite decomposition into terminal amounts. In particular

$$
 x\in[nd,nCd]\quad\text{for some integer }n\ge1.
$$

This is an existence argument. We never have to wait for a physical run to generate a whole decomposition. For the registered errors $C=1.00825756\ldots$. The [band table](widthofastep-data.csv) includes larger errors. Exact equal sizes do not follow. Two distinguishable pieces of sizes 1 and 1.004, independently routed with the usual probabilities and accessible once each, have the same two path distributions and satisfy the relaxed order. The amount identifies the remaining pieces.

## Allocation bounds at the first six levels

Here are the [certified bounds](widthofastep-allocation.csv) for $\epsilon=0.001$ and $\eta=0.005$. The first calculation used the largest error of any smaller state at every downstream branch. It lost all usefulness at six. Taking the incoming moments into account improves it.

| Inputs through level | First total variation bound | With transmitted moments |
|---:|---:|---:|
| 1 | 0.001620 | 0.001620 |
| 2 | 0.019657 | 0.016632 |
| 3 | 0.074914 | 0.041616 |
| 4 | 0.232517 | 0.087268 |
| 5 | 0.693764 | 0.158371 |
| 6 | 1 | 0.262716 |

These are upper bounds, with no claim of optimality. Use the outward constants $C_0=1.009$, $\delta_0=0.00162$, $G_0=0.238$. For inputs at most $6C_0d$, the bands are disjoint and the corresponding integer labels add. Indeed the sum of the child labels puts their total in its own band, which must be the unique parent band. For input label $n$, let $v$ be the direct label distribution, $w$ the twice transmitted label distribution and $z=v_0$. Any pairing of different labels costs at least $d[1-(n-1)(C_0-1)]$. Consequently

$$
 \operatorname{TV}(v,w)\le \rho_n=\frac{\epsilon n C_0}{1-(n-1)(C_0-1)},\qquad
 z\le \frac{G_0}{G_0+0.380^2 n}.
$$

The second bound is the one-sided variance inequality at zero, since $EA\ge0.380 x$ and $\operatorname{Var} A\le G_0dx$. For $n=1$ the mean bound already bounds the allocation error by $\delta_0$.

### A checkable finite inverse

Let $D_n$ bound the total variation error relative to $\beta_n=\operatorname{Bin}(n,p)$ at label $n$, uniformly in the precise input size in its band. Put $D_0=0$. Let $J$ reverse labels, $T$ send each integer $k$ to a binomial sample of size $k$ and transmission $q$, and $e_n$ be point mass at $n$. Scalar reuse implies

$$
 w=zJv+TJv-zT e_n+u,\qquad
 \|u\|_{\rm TV}\le\sum_{i=1}^n v_i D_{n-i}.
$$

The no-diversion branch retains exactly the same input and is handled separately. On the other branches average the lower-level errors over all possible amounts. Since $J\beta_n=T e_n$ and $TJ\beta_n=\beta_n$, subtraction gives

$$
 M_z(v-\beta_n)=v-w+u,\qquad M_z=I-zJ-TJ .
$$

On zero-sum vectors, let $H$ bound the inverse norm of $M_z$ in total variation. With $m=n-i$ the transmitted label and $m\le R/d$, put

$$
 m_1=0.620 n C_0,\qquad m_2=m_1^2+G_0 n C_0.
$$

These bound its first two raw moments using the mean and variance bounds. The branch $i=0$ accounts for $zn^r$ of moment $r$. Hence one may take the maximum over allowed $z$ of

$$
 H\left[\rho_n+\min\left\{
 (1-z)\max_{k<n}D_k,\quad
 (m_1-zn)\max_{1\le k<n}\frac{D_k}k,\quad
 (m_2-zn^2)\max_{1\le k<n}\frac{D_k}{k^2}
 \right\}\right]
$$

as the next bound, capped at one. Use only the first entry to reproduce the earlier attempt. For analog action transport divided by the input, rounding to the label costs at most $C_0-1$ in addition to the probability bound.

[Interval certificates](widthofastep-intervals.csv) cover every allowed $z$ in cells of width at most 0.01. Floating point proposes a rounded inverse $B_0$ at the cell midpoint and $\bar q=0.618034$. The program recomputes the certificate with integers and rational arithmetic. On zero-sum vectors the induced norm of a matrix is half the largest absolute column-difference sum, since a unit signed mass is a mixture of transfers between pairs. For midpoint matrix $M_0$ and cell radius $r$, take

$$
 a=\|I-B_0M_0\|+\|B_0\|(r+2n\,10^{-6}),\qquad H=\|B_0\|/(1-a).
$$

This is valid when $a<1$, checked in every cell. A shared-uniform coupling changes a binomial column by at most $n|q-\bar q|$ in total variation, giving the stated bound for signed differences. The inverse estimate follows by the triangle inequality. An independent floating solve at both ends and the midpoint checks residuals to $10^{-9}$. The [controls](widthofastep-controls.csv) include altered three-unit probabilities that preserve the first two moments.

## What a finite instrument can and cannot establish

For six predeclared sizes and two empirical distributions per size use independent trials and the [Massart bound](https://doi.org/10.1214/aop/1176990746). The two-sample transport uncertainty divided by the input is at most $2\sqrt{\log(24/0.01)/(2N)}$ simultaneously at 99% confidence, by integrating the cumulative distribution errors and taking a union bound. A sampling allowance 0.001 alone takes **15,566,449 launches per distribution** by this conservative design. This allowance must be *added* to the observed discrepancy. For an overall ceiling 0.001 one would need a smaller sampling allowance, headroom for finite resolution and a separate budget for estimating the noise order. To challenge a proposed tolerance, require a lower confidence limit above it, retaining missed readings with worst-case intervals. [Seeded sampling checks](widthofastep-trials.csv) use six as the multiplicity and simulate the three-unit comparison. Run `python3 LocalExchange/widthofastep.py` with seed 82005.

**Missing weak inputs are decisive.** On any tested integer ladder through six, use the usual reference counts. Also admit an untested continuum of sharp amounts strictly below 0.1, with deterministic division in proportions $p,q$. The class including zero is closed, and the path identity holds even on the weak states. Every check confined to the integer ladder passes. The noise order across the two sectors fails and there is no minimum step. Restricting attention to detectable preparations would hide precisely the missing premise. The step inferred here is conditional on the whole preparation class. A standard optical calculation that starts with the photon energy remains much shorter.
