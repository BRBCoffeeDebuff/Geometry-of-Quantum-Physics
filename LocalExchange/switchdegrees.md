# 79L · Trading angular terms

[Index](README.md) · [Prior work and test design](switchdegrees-protocol.md) · [Program](switchdegrees.py) · [Data](switchdegrees-data.csv) · [Proof](switchdegrees-proof.csv) · [Scan](switchdegrees-scan.csv) · [Spectrum](switchdegrees-spectrum.csv) · [Samples](switchdegrees-trials.csv) · [Replay](README.md#replay)

**The two devices can trade jobs.** In [79J](oneknob.md) a tilted source and a threshold meter, acting independently, together reproduce the usual quantum probabilities. Each eliminates every other unwanted angular ripple. We now know that a finite number of ripples can change sides.

The first attempt looked right on paper but required a negative source probability. The next successful attempt exchanges terms 3 and 4 in the list of higher odd angular degrees, meaning degrees 7 and 9. The mean incoming polarization changes from .874019 to .861959 and the mean fraction moved from .309310 to .306642. Every angular probability stays the same.

![The first exchange requires a negative density. A different exchange works, but changing just one device gives a visible error.](switchdegrees.png)

**There are countably infinitely many different pairs** in the smooth single-edge class of [79K](tiltedge.md). They can be indexed by finite lists of integers, with a positivity check. A scan of the answer frequencies alone cannot recover the two devices. Even the allowed polarization averages have accumulation points.

For a calibration check on the two specific pure-wave sources, measure the forward component before redistribution on independent classical launches. A midpoint cut at .867989 separates them. With absolute bias below .001 and 500,000 readings in $[0,1]$ the one-sided Hoeffding error for either specified source is below $1.1\,10^{-11}$. This assumes the range is certified and all pulses count. Imperfect degree of polarization, drift or a gain offset can swamp a difference of .01206. Distinguishing the two examples does not identify an arbitrary member of the family. Swapping just one device is another control. In the figure the one-sided changes generate angular errors near .9 percentage points.

## What is classified

Use independent unit-length incoming directions and symmetric thresholds with the power and smoothness assumptions of [79K](tiltedge.md). The result classifies the **axial distribution** of inputs and the threshold law. For sufficiency choose uniform independent source azimuth. Averaging over the analyzer azimuth gives the same necessary restrictions even if the source is not symmetric. Additional azimuthal information is outside the classification.

The indexing rule uses two finite sets of the same size, a set $O$ of positive odd indices and a set $E$ of positive even indices. They specify exceptions to the usual alternation. The lists can be empty. Choose which device normally cancels the odd indices. The calculation below gives at most one pair for these choices. Test that the resulting physical densities are nonnegative and have the required edge behavior. The intermediate signed expressions are mathematical tools. Negative physical probabilities disqualify a pair.

## 1. Put both devices on the same half interval

Write $J_m(x)=C_m^{3/4}(x)/C_m^{3/4}(1)$ for normalized Gegenbauer polynomials, $w(x)=(1-x^2)^{1/4}$, $H=\int_0^1w$, $\lambda_m=m(m+3/2)$. These are the symmetric Jacobi polynomials from 79J, with $J_m(1-2y)=F_m(5/4,y)$.

On the source side take $y=1-U^2$, $c=1$, and weight the law by $U$. On the meter side take $y=T^2$, $c=1/2$, and weight by $1-T^2$. Normalize each weighted law to mass one, denoted by $\mu$. Both live in $[0,1/2]$. The required angular cancellation at degree $2m+1$ for $m\ge1$ is exactly that at least one of the two expectations $E_\mu F_m(c,y)$ vanishes.

There is a useful inverse to the beta averaging in 79J. On continuously differentiable functions on $[-1,1]$ put
$$
 L(\varphi)=E\left[\varphi(1-2yD)-\frac{2yD}{c}\varphi'(1-2yD)\right],
 \quad D\sim{\rm Beta}(5/4,c-1/4)
$$
independent of $y$. The functional only uses $[0,1]$. On powers $((1-x)/2)^j$ it multiplies $E y^j$ by
$$
 (1+j/c)(5/4)_j/(c+1)_j=(5/4)_j/(c)_j.
$$
Thus $L(J_m)=E_\mu F_m(c,y)$, $L(1)=1$, and the functional determines $\mu$ by polynomial density. To go back from a finite signed measure $L(dx)$ to $\mu$, take $y=(1-x)D'/2$ with $D'\sim{\rm Beta}(c,5/4-c)$ and integrate against $L$. This reverses each moment. Finally undo the original weights, normalize, and restore the fair sign on $T$.

## 2. Why only finite lists are needed

Call the functional killing all high odd indices $L_A$ and the one killing all high even indices $L_B$. Both exist by [79K](tiltedge.md), which fixes their eventual behavior. They must have the forms
$$
 L_A=a_0\delta_0+w(x)\sum_{o\in O} a_o J_o(x)\,dx,\qquad
 L_B=w(x)\sum_{e\in E\cup\{0\}} b_e J_e(x)\,dx
 \quad(0\le x\le1),
$$
with $b_0=1/H$. Here the exceptional coefficients indexed by $O,E$ are nonzero.

Indeed the odd part of $L_A$ on $[-1,1]$ has only finitely many nonzero polynomial coefficients. It equals the corresponding polynomial times $w$ by orthogonality. Equality extends from polynomials to $C^1$ functions by uniformly approximating the derivative and fixing one value. On $x>0$ this determines $L_A$ itself, since its reflection has no support there. The even part determines $L_B$ in the same way. A remaining functional at zero could depend only on the value and first derivative there. To see this, localize by a smooth cutoff of width $\epsilon$ about zero. A function vanishing there with its first derivative has localized $C^1$ norm tending to zero. A term measuring the derivative is excluded for both functionals by testing $x$ times the cutoff. These test functions have bounded derivatives and tend with their derivatives to zero away from zero. The inverse formula has $\Pr(1-2yD=0)=0$, so dominated convergence applies. Only $L_A$ can have a mass at zero since the even part of $L_B$ has none.

The equation $-[(1-x^2)w J_m']'=\lambda_m w J_m$ gives, by integration on the half interval,
$$
 \int_0^1 w J_e J_o=\frac{J_e(0)J'_o(0)}{\lambda_o-\lambda_e}.
$$
Neither numerator factor is zero. Within each parity the polynomials remain orthogonal. Define
$$
 R_A(z)=a_0+\sum_{o\in O}\frac{a_o J'_o(0)}{\lambda_o-z},\qquad
 R_B(z)=\sum_{e\in E\cup\{0\}}\frac{b_e J_e(0)}{z-\lambda_e}.
$$
Then $L_A(J_e)=J_e(0)R_A(\lambda_e)$ and $L_B(J_o)=J'_o(0)R_B(\lambda_o)$. Every $e\in E$ must be a zero of $R_A$ at $\lambda_e$. Every $o\in O$ gives a zero of $R_B$ at $\lambda_o$. The numerators have degrees at most $|O|$ and $|E|$ respectively. Neither is identically zero since $R_A(0)=1$ and $R_B$ has residue $1/H$ at zero. Hence $|O|=|E|$. The unique rational functions are
$$
 R_A(z)=\frac{\prod_{e\in E}(1-z/\lambda_e)}{\prod_{o\in O}(1-z/\lambda_o)},
 \qquad
 R_B(z)=\frac{1}{HzR_A(z)} .
$$
Their partial fractions recover all coefficients. Conversely these formulas ensure every required zero. If the reconstructed pair is admissible, north-pole certainty sets the linear normalization as in 79J. Thus the lists and the positivity condition are sufficient as well as necessary.

## 3. Physical polarization from the lists

Undoing the weights requires multiplying by $(1-y)^{-1/2}$ or $(1-y)^{-1}$. Averaging these factors over $D'$ gives the **same function** on both sides,
$$
 \Psi(x)={}_2F_1(1/2,1;5/4;(1-x)/2).
$$
This follows by expanding the binomial and using beta moments. The hypergeometric equation gives the same differential equation as for $J_m$ with eigenvalue $-1/2$. Integration by parts as above gives $L_A(\Psi)=\Psi(0)R_A(-1/2)$ and $L_B(\Psi)=\Psi'(0)R_B(-1/2)$. Incoming mean polarization is the reciprocal of the source normalization. Consequently, compared with the corresponding no-exchange alignment, multiply by $R_A(-1/2)$ if the source is $B$, and divide by it if the source is $A$. This is a necessary condition on a field observable. An arbitrarily accurate fit is different from an exact equality here.

## 4. Positive examples beyond the original two

Use $A$ for the edge meter and $B$ for the band source. Swap a single odd $o$ with even $e=o+1$. The signed forms reduce to
$$
 L_A=\frac{\lambda_o}{\lambda_e}(\delta_0+aJ_o w\,dx),\quad
 L_B=\frac{(1+bJ_e)w\,dx}{H},\qquad
 a=\frac{\lambda_e-\lambda_o}{J'_o(0)},\quad b=\frac{\lambda_e-\lambda_o}{\lambda_o J_e(0)}.
$$
To check positivity **after** beta averaging set $r=1-2y$. After removing positive factors, the physical densities have signs determined by
$$
 A(r)=1+a r\,E[(1+r t)^{1/4}J_o(rt)]/(3/4),\quad t\sim{\rm Beta}(1,3/4),
$$
$$
 B(r)=E[(1+r t)^{1/4}(1+bJ_e(rt))],\quad t\sim{\rm Beta}(1,1/4).
$$
In fact the densities in $r$ are proportional to $r^{-1/4}(1-r)^{-1/2} A(r)/(1+r)$ and $r^{1/4}B(r)/\sqrt{(1+r)/2}$ respectively. This follows by changing variables in the beta integral over $0\le x\le r$ and setting $x=rt$. Both shapes are smooth. Positivity throughout keeps the required powers.

For $(1,2)$ the source shape at one is negative. For $(3,4)$ the coefficients are $-85/12$ and $85/36$. The [rational certificate](switchdegrees-proof.csv) gives $A(r)>.365$ and $B(r)>.497$ for the entire interval. Expand $(1+x)^{1/4}$ through degree 16. The alternating remainder is bounded by the first omitted absolute term for $0\le x\le1$. Use $|J_m|\le1$ and integrate powers against the beta moments. Expand the resulting polynomial in the Bernstein basis of degree 80. For a monomial of degree $j$ its coefficient at index $i$ is $\binom{i}{j}/\binom{80}{j}$. Since the basis is nonnegative and sums to one, the extreme coefficients plus the tail allowance provide rigorous bounds.

## 5. Why there are infinitely many

As $o\to\infty$ along odd indices, $|J_e(0)|$ is of order $e^{-3/4}$, $|J'_o(0)|$ of order $o^{1/4}$ and the weighted $L^2[0,1]$ norm of $J_o$ of order $o^{-3/4}$. These follow from [the Gegenbauer norm](https://dlmf.nist.gov/18.3.T1), $C_{2j}^\lambda(0)=(-1)^j(\lambda)_j/j!$, $C_n^\lambda(1)=(2\lambda)_n/n!$, the derivative formula and gamma ratios. Thus $b\to0$ and $|a|\|J_o\|_2$ stays bounded. The source shape becomes positive uniformly by [the endpoint bound](https://dlmf.nist.gov/18.14.E4).

For the meter, $A(r)-1$ is $a r^{1/4}$ times the weighted inner product of $J_o$ with
$$
 K_r(x)=1_{\{x<r\}}(r-x)^{-1/4}(1-x)^{-1/4}.
$$
These kernels, including $K_0=0$, form a compact set in $L^2(w)$ as $r$ varies over $[0,1]$. The integral of the squared kernel times $w$ over $0<r-x<\epsilon$ is bounded uniformly by a constant times $\epsilon^{1/4}$, since $1-x\ge r-x$. Away from that strip continuity follows by dominated convergence. The normalized odd polynomials are orthonormal and their inner products tend to zero uniformly on this compact set by a finite net and Bessel's inequality. Therefore $A(r)\to1$ uniformly. Both physical laws are positive for all sufficiently large adjacent exchanges.

Their polarization multipliers $(1+1/(2\lambda_e))/(1+1/(2\lambda_o))$ are strictly less than one and tend to one. Thus the set of distinct exact alignments is infinite. It is at most countable by the finite-list result. This does not establish a detectable gap between nearby laws.

## Checks and decision

Run `python3 -B LocalExchange/switchdegrees.py` in the [pinned environment](README.md#replay). The [scan](switchdegrees-scan.csv) retains all adjacent trials through odd index 23. It is not a certificate for the unproved individual rows. Exact rational integration checks the half-interval identity through index 23. [Direct quadrature](switchdegrees-data.csv) and [angular moments](switchdegrees-spectrum.csv) check the two certified working pairs and mismatched controls up to degree 33. In the plot only degrees 7 or 9 and the slope can change for the two mismatches by the exact cancellation argument. Independent [source and meter draws](switchdegrees-trials.csv) use positive densities, seed 79012 and 225,000 trials per design. The largest checked discrepancy from the target for matched pairs was below .00138. Draws are reused across directions.

**Decision.** The exact angular law sharply restricts a smooth independent model and still leaves infinitely many mechanisms. The conventional squared projection needs no such mechanism for its rate prediction. None of the exchanges explains the physical selection of a noise law, an indivisible action unit or a permanent record.
