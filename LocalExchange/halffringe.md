# 88L · Why an extra phase visit can buy nothing

[Index](README.md) · [Prior work and test design](halffringe-protocol.md) · [Program](halffringe.py) · [Data](halffringe-data.csv) · [Gains](halffringe-trials.csv) · [Settings](halffringe-settings.csv) · [Replay](README.md#replay)

**Imagine trying to draw a sharp step with a limited number of waves.** A real detector probability must stay between zero and one. The best curve can touch the ceiling several times. Going above it even briefly would give an impossible prediction. Those contact points turn out to be familiar integration nodes.

For the two-arm [difference comparator](twodrifts.md), fix the phase advance per visit at $\theta=\pi(p-x)$. The entire allowed difference interval covers the phase circle once. At this fixed scale, a second visit buys no improvement in the worst average calibration. The third helps. The fourth adds nothing. This pairing continues exactly.

| Visits allowed | Smallest worst absolute bias in percentage points |
|---:|---:|
| 1 or 2 | 18.169 |
| 3 or 4 | 11.015 |
| 5 or 6 | 7.892 |
| 7 or 8 | 6.146 |
| 15 or 16 | 3.259 |
| 31 or 32 | 1.679 |

![The best responses hit the ceiling at specific angles and their worst average error falls every other visit](halffringe.png)

At seven visits the 70/30 output averages 69.725%. That good fit at one gain hides an error of 5.20 percentage points at 1/99. The worst errors occur as the gain approaches either endpoint. This does **not** optimize the phase advance. At one visit the [best free scale](twodrifts.md) already does better than the first row.

## The precise limit

For a fresh uniform hidden $x\in[0,1]$, the receiver sees only identical applications of a two-eigenvalue phase transformation with relative phase $\theta$. Each use is $I-Q+e^{i\theta}Q$ for a fixed nontrivial projection, up to a common phase. Intervening operations and final binary readout are independent of both $x$ and $p$. Extra modes and measurement feedback are allowed. Every outcome is counted. There is no independently observable absolute phase of the device or extra register giving the gain. Write $f(\theta)$ for conditional probability of answer 1 and $A(p)=\int_0^1 f(\pi(p-x))dx$.

Let $n\ge1$ be the maximum visits, $r=\lceil n/2\rceil$, and $(u_j,w_j)$ the $r$ Gauss–Legendre nodes and weights on $[-1,1]$. Then

$$
 \min_f\max_{0\le p\le1}|A(p)-p|
 =\frac12-\frac1{2\pi}\sum_{j=1}^r\frac{w_j}{\sqrt{1-u_j^2}} .
$$

The optimizing response can be synthesized with just two live modes. The proof combines established polynomial and measurement methods in the [literature screen](halffringe-protocol.md). No originality claim for those methods.

## Proof in four steps

**1. Count the harmonics.** After $n$ visits each amplitude is a polynomial in $z=e^{i\theta}$ of degree at most $n$, by multiplication and addition. Individual histories can be kept orthogonal until readout or their probabilities summed. Each probability is therefore a real trigonometric polynomial of degree at most $n$ with $0\le f\le1$ on the full circle. A product using the inverse instead of the forward phase at any specified step is the same up to global phase after exchanging the subspaces. Coherently using a third phase eigenvalue would require a new bound.

Conversely, for any such $f$, factor $f$ and $1-f$ separately as squared moduli of two ordinary polynomials of degree at most $n$ by Fejér–Riesz. Their vector has unit norm on the circle. [The degree-reduction construction](zzthin.md) implements it with two modes and at most $n$ changes of phase, each in a known rotated basis.

**2. Reduce the whole calibration to one integral.** The [88K endpoint identity](twodrifts.md) makes the objective the larger of $A(0)$ and $1-A(1)$. Reflecting $f$ to $1-f(-\theta)$ exchanges these two errors. Averaging equalizes them without worsening the maximum. Now $S=2f-1$ is odd with $|S|\le1$. Its finite sine series is $\sin\theta\,P(\cos\theta)$ with $\deg P\le n-1$. The error becomes

$$
 \frac12-\frac1{2\pi}\int_0^\pi S(\theta)d\theta
 =\frac12-\frac1{2\pi}\int_{-1}^{1}P(t)dt,\qquad
 |P(t)|\le g(t)=(1-t^2)^{-1/2}\quad(-1<t<1).
$$

**3. A lower bound on error.** The $r$-node Gauss rule integrates every polynomial through degree $2r-1$, covering $n-1$ whether $n=2r-1$ or $2r$. Positivity of all weights gives $\int P=\sum_j w_j P(u_j)\le\sum_j w_j g(u_j)$. This is an upper bound on the useful area under the response.

**4. Attainment requires checking both sides of the probability constraint.** Let $P$ be the Hermite polynomial matching $g,g'$ at all $u_j$. By symmetry and uniqueness it is even of degree at most $2r-2$, so the smaller member of each pair already suffices. The Hermite remainder is a positive multiple of $\prod_j(t-u_j)^2$ off the nodes since $g^{(2r)}>0$ on the open interval. The latter follows termwise from its positive even power series on compact subintervals. Thus $P\le g$.

To check the other bound, use the Legendre polynomial $L_r$ and cardinal functions $\ell_j(t)=L_r(t)/[(t-u_j)L_r'(u_j)]$. Legendre's equation gives $\ell_j'(u_j)=u_j/(1-u_j^2)$. Substitution into the value-and-derivative interpolation formula gives

$$
 P(t)=\sum_j\ell_j(t)^2\frac{1-tu_j}{(1-u_j^2)^{3/2}}>0
 \quad(-1\le t\le1).
$$

Every coefficient multiplying a square is positive and the cardinal functions sum to one. Therefore the lower constraint also holds. At all nodes $P(u_j)=g(u_j)$, attaining the quadrature bound. At $\theta=0,\pm\pi$ the sine vanishes and the device guesses fairly. In particular it never produces a literal discontinuity. The next larger Gauss order strictly improves the integral since the old polynomial touches $g$ only at its own $r$ nodes and cannot touch at all $r+1$ new nodes.

**Example.** For three visits the nodes are $\pm1/\sqrt3$ of weight one. The best bias is $1/2-\sqrt{3/2}/\pi=.11015\ldots$. Their images under $\arccos$ identify where the first probability must be exactly one.

## Tests and an optical interpretation

Run **python3 -B LocalExchange/halffringe.py**. A separate linear program optimized all sine coefficients through degree nine with inequalities at 8,193 angles. The discrepancy from the formula was below $2.2\times10^{-8}$. Finite-grid inequalities can admit slight overshoots and do not prove the bound. Independent integration of the conditional response on each launch interval gave endpoint errors within $2.2\times10^{-13}$ through 255 visits. Scaling the contrast up by 2% broke the probability constraint by about .01. The table also gives the ordinary sine-weighted phase estimate with the sign of the estimated phase. Its bias follows by integrating the Fourier kernel against the two semicircles.

[Two-mode settings](halffringe-settings.csv) are supplied for 1, 3, 5, 7, 9, 15 and 31 visits. Step zero gives the prepared unit vector. Each later row gives the complex direction $v$ to which the device phase is applied, $I+(e^{i\theta}-1)vv^\dagger$. Read the squared first component. The program uses the exact unit-circle contact locations and computes the other roots numerically. Errors on 8,192 shifted phases were below $10^{-11}$. No numerical conditioning claim at arbitrary degree.

For a new instrument test choose $p=.01$ and seven visits. The predicted first-answer probability .06200 differs from the target .01000 by .05200. With calibrated common transmission .72 over the **whole** device, ideal single photons and well-separated gates, first clicks occur at .04464 per gate against .00720 for an ordinary analyzer with the same total transmission. Other single clicks take the remainder of .72, missed gates .28, coincidences zero. Use 10,000 independent gates per arm. Reject equality for an excess above .01731 plus certified bias at one-sided .05. Measure phase per visit independently, randomize the share, verify common loss and audit false clicks and all gate patterns. A discrepancy checks a constrained encoding. Standard quantum theory predicts both results.

The geometric lesson is a limit on encoding a decision into a phase. The usual analyzer prepares the gain directly and needs no unknown auxiliary share. This work has not derived that preparation or an action unit. The half-turn choice gives a useful exact benchmark. Whether its even-visit plateau survives other phase scales is open here.
