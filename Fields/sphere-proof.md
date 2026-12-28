# 26X · A finite test with a sharp constant for all odd sizes

[Physical picture and counts](sphere.md) · [Prior results and protocol](sphere-protocol.md) · [Record](README.md)

## Domain and theorem

Let $\rho$ be a trusted singlet with its second half acted on by a fixed trace-preserving completely positive channel to any finite odd number $M$ of spin halves. Use dimensionless spin generators with $J_v=\sum_i\sigma^{(i)}_v/2$. Every output is retained. On this space all projected spin eigenvalues are half odd integers. The matched failure effect is

$$
 F(v)=\tfrac12(I+\sigma_v\otimes\operatorname{sgn}J_v).
$$

Tracing either reference projector against the initial singlet gives the opposite input pole with probability $1/2$. Thus this is also the error for a channel fed either pole and checked against the supplied sign, provided it learns nothing else about the choice.

Collective spin decomposes into spin $j$ times a multiplicity space with $j=1/2,3/2,\dots,M/2$. Every $F(v)$ is block diagonal and acts trivially on multiplicities. Let $P$ project on the singlet of the reference with an output spin-half factor, including every such multiplicity. Each $F(v)$ kills $P$. For the weighted mean $H$ below and normalized $\rho$ we prove

$$
 H\succeq (I-P)/6,\qquad e=\operatorname{tr}(\rho H)\ge w/6,\qquad w=1-\operatorname{tr}(\rho P).
$$

No distribution of matched axes with equally likely poles can improve the constant simultaneously for all $M$. For $M=1$ the same design gives $2/3$ in place of $1/6$.

## Continuous benchmark and upper limit

Inside one spin $j$, set $C=\sum_i\sigma_i\otimes J_i$. Addition of angular momenta gives $C=J_{\rm total}^2-j(j+1)I-3I/4$, with values $-(j+1),j$ on total spins $j-1/2,j+1/2$. For any real list $b_m$, replace the failure score in the joint eigenbasis of $\sigma_v,J_v$ by $b_{sm}$ for reference sign $s$ and spin projection $m$. Average over the sphere. Rotation invariance and the two inequivalent irreducibles give a linear combination of $I,C$. Its traces against those two matrices give

$$
 H_{\rm av}=\langle b_m\rangle I+
 \frac{\langle m b_m\rangle}{j(j+1)}C,\qquad
 E_-=\langle(1-m/j)b_m\rangle,\quad
 E_+=\langle(1+m/(j+1))b_m\rangle .
$$

Here brackets average the $2j+1$ projections uniformly. Indeed $\operatorname{tr} C=0$ and its normalized squared trace moment is $j(j+1)$. For the failure score $b_m=1_{m>0}$ the positive projections sum to $(j+1/2)^2/2$. Thus

$$
 E_-=\frac{2j-1}{8j},\qquad E_+=\frac12+\frac{2j+1}{8(j+1)} .
$$

The only zero is the reference singlet. The smallest positive value is $1/6$ at $j=3/2$. The invariant state
$\rho_-=(jI-C)/[(2j+1)2j]$
is the normalized lower projector. Its reference marginal is $I/2$, so the singlet version of the Choi correspondence supplies a deterministic quantum channel. It has this same error along **every** axis. At $j=3/2$ it has $w=1$. Mixing with an ideal channel achieves equality at any $w$ for every odd $M\ge3$. The three-copy universal cloner also gives majority error $1/6$ by summing [Gisin and Massar Eq. 2](sphere-protocol.md#priority-screen).

## The 81 axes

Take the nine zeros $z_i$ of Legendre $P_9$ with Gauss weights $a_i$ summing to two. At each height use 18 longitudes $\phi_l=2\pi l/18$ with weight $a_i/36$ each and transverse radius $\sqrt{1-z_i^2}$. This integrates every Cartesian polynomial of degree at most 17 exactly against normalized area. The longitude sum kills every nonconstant Fourier mode present. Only even total transverse powers survive, giving polynomials in height of degree at most 17. Gauss integration completes the argument. Since $F(-v)=F(v)$, retain $l=0,\dots,8$ at each height with weight $a_i/18$. The same reduction applies below to every even score.

For $j\le15/2$ the sign is exactly an odd polynomial in $J_v$ of degree at most $2j$ by spectral interpolation. The additional $\sigma_v$ brings the total degree to at most 16. Therefore the continuous calculation already proves the claim on these sectors.

## One polynomial covers every larger spin

Set $k=j+1/2$, $u=1/k$, $x=(m+1/2)/k$. The projections become the grid $-1+u,-1+2u,\ldots,1$. The half-step shift puts the last negative projection at zero and preserves $m>0\iff x>0$. Use the unique degree at most 16 polynomial $B$ with $B(0)=0$ and at each of

$$
 z=\pm32/100,\ \pm61/100,\ \pm84/100,\ \pm97/100
$$

impose $B(z)=1_{z>0}$ and $B'(z)=0$. The distinct roots with these multiplicities give uniqueness. [Exact construction](sphere_certificate.py) · [Coefficients](sphere-polynomial.csv). On the entire interval $[-1,1]$,

$$
 -1\le B(x)\le 1_{x>0}.
$$

Here and below the following finite rational checks are part of the proof. Split at all nodes and zero. On $[a,b]$ expand $B(a+t)=\sum c_r t^r$. In degree $d$ the Bernstein coefficients are
$\beta_i=\sum_{r\le i} c_r(b-a)^r \binom{i}{r}/\binom{d}{r}$.
Their convex hull contains the polynomial range, by the binomial theorem. On each of the ten pieces every coefficient is at least $-1$ and at most $1_{b>0}$. At the shared endpoint zero use $B(0)=0$. The function **minorant** checks the inequalities by integer fractions.

Replace $F(v)$ on these larger blocks by

$$
 L(v)=\sum_{s=\pm1}\frac{I+s\sigma_v}{2}\otimes B((sJ_v+I/2)/k).
$$

Joint diagonalization gives $L(v)\preceq F(v)$ pointwise. This signed lower score need never be measured. Its even powers in $J_v$ have degree at most 16, and its odd powers have degree at most 15 before multiplying by $\sigma_v$. It is even in $v$. Its grid average therefore equals the continuous average, whose two eigenvalues are

$$
 \frac{\langle(1\pm x)B(x)\rangle}{1\pm u/2}.
$$

For clarity, to verify both are above $1/6$ with no cutoff in $j$, write $M_r(u)=\langle x^r\rangle$. Telescoping $x^n-(x-u)^n$ from the left to right endpoint yields the recurrence starting at $n=1$

$$
 M_{n-1}=\frac{1-(-1)^n}{2n}+
 \frac1n\sum_{r=2}^n(-1)^r\binom nr u^{r-1}M_{n-r}.
$$

Use it through $n=18$. Form $D_\pm=\langle(1\pm x)B(x)\rangle-(1\pm u/2)/6$. On $[0,1/9]$ the minimum Bernstein coefficients of $D_-,D_+$ exceed 0.00529 and 0.496 respectively. [Every rational coefficient](sphere-certificate.csv) is generated by **bounds**. All $k\ge9$ fall in this interval, proving the claim. This argument has no uniform large-spin limit assumption.

The rounded nodes were selected during exploration. The two lower orders tested gave limiting lower estimates 0.12154 and 0.15285. Neither proves the target. [Attempts](sphere-attempts.csv). No minimality of 81 is inferred.

## What the weight controls

Purify the channel by an isometry $V$ from the input qubit into output and environment. Project its normalized singlet purification by $P$. The result is the singlet times a fixed vector $t$ in multiplicity and environment space. This is the purification associated with $V_0 x=x\otimes t$, in the spin-half sector. Its squared norm is $1-w$. Vectorization gives $\|V-V_0\|_F^2=2w$. For each pure input $x$ of unit norm, the distance of $Vx$ from the line spanned by $V_0x$ is at most $\sqrt{2w}$. This distance equals the pure-state trace distance from the normalized ideal vector, so any individual majority probability differs from the spin-half answer by at most $\min(1,\sqrt{12e})$. The zero projection case is trivial. Convexity covers mixed inputs. This bound can waste considerable precision. It applies to the sign statistic and gives no promise for comparisons that inspect multiplicity or the full array of raw outcomes.

## Calibration

Suppose each chosen common axis moves by at most $\tau$ radians, the probability weights change by total variation at most $\zeta$, and the reference axis differs from the actual majority axis by at most $\delta$. The channel is still fixed. On small blocks use the true failure effect, and on large blocks use $L$. Along a great circle each unit-vector expectation of this surrogate is a real trigonometric polynomial of degree at most 16 and absolute value at most one. [Bernstein's derivative inequality](sphere-protocol.md) gives operator norm change at most $16\tau$. A weight change costs at most $2\zeta$. The ideal singlet is still annihilated for common axes, with no cross terms. Thus both costs reduce the gap on the complement only. Restoring relative mismatch changes the true effect by at most $\|\sigma_{v'}-\sigma_v\|/2\le\sin(\delta/2)$ for $0\le\delta\le\pi$. With positive denominator,

$$
 w\le\frac{e_{\rm actual}+\sin(\delta/2)}{1/6-16\tau-2\zeta}.
$$

Use an upper confidence limit for the actual mean including remaining readout bias. Verify source fidelity independently by reference tomography, directions by calibrated spin rotations and selection probabilities by independent randomizer tests. Avoid charging the same uncertainty twice. Per-spin rotation mismatch, a source correlated with the receiver, selective losses, time dependence or hidden setting information require new bounds. Even $M$ would require a physical tie rule.

## Attempts to break the bound

[Direct matrix code](sphere.py) diagonalizes actual spin projections and sums projectors, without evaluating the polynomial. [Spectra and witnesses](sphere-gaps.csv) give the smallest observed nonideal eigenvalues among 15 sampled values of $2j$ up to 85.

| Grid | $2j$ at a failure or minimum | Error |
|---|---:|---:|
| Single axis | 3 | 0 |
| Cartesian | 9 | 0.0416667 |
| Tetrahedral | 7 | 0.0555556 |
| Icosahedral | 13 | 0.0800000 |
| 25-axis product | 15 | 0.1665804 |
| 81-axis product | 3 | 0.1666667 |
| Same with specified drift up to 0.1° | 3 | 0.1666115 |

For $j>1/2$ mix a minimizing eigenvector equally with its simultaneous spin reversal. Reversal flips both spins and leaves the failure operator invariant. It reverses the reference Bloch vector, so this positive state has marginal $I/2$. Every reported bad block can therefore be attained by a physical channel. No permission to choose a different channel for each sampled axis is needed. The smaller grids give numerical counterexamples to the **same constant**. They may still give useful weaker bounds.

The 81-axis rule agreed with the entire continuous operator through $2j=15$ within $2\times10^{-15}$ in operator norm. Beyond that range the actual operators need not agree. Holdouts and marginal, symmetry and cloner checks passed at $10^{-10}$. The conservative drift floor for the specified example is 0.13874. The numerical scan probes only selected spins. The infinite tail follows from the inequalities above.

[Reproduction](README.md#reproduction) · [Figure script](sphere_plot.py). All probabilities are dimensionless. No timing or action law enters.
