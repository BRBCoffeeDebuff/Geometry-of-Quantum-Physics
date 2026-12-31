# 37O · What a single finite subdivision can certify

[Main result](joint-proof.md) · [Grid](joint-grid.csv) · [Calibration sensitivity](joint-bias.csv) · [Solver](joint.py)

**One finite comparison is enough for an error bound.** When the wave is divided into $M$ independent pieces, compare a piece with a count model that gives the same prescribed illumination. Allow mistakes if the destinations differ, if there are multiple payments in a piece, or if the total deviation of the amounts is excessive. This proof needs no infinite divisibility. It is intentionally conservative.

## Inputs and claim

Suppose the joint report has the distribution of $S=\sum_{\ell=1}^M X_\ell$ for this one $M$, with independent identically distributed nonnegative vectors. Measure $B,B_i,F_1,F_2$ of the sum as in [the main comparison](joint-proof.md). With exact equality of laws one can use the direct instrument's statistics. Otherwise use the split sum's own statistics. Neither the target blank probabilities nor the ideal scores are imposed here.

For a single cell let $K$ be the number of positive ports, $A=\|X\|_1$ and $I=1_{\{A>0\}}$. Taking roots gives

$$
b=B^{1/M},\quad a=1-b=P(I=1),\qquad
a_i=1-B_i^{1/M}=P(X_i>0).
$$

Two nonnegative diagnostics follow,

$$
H_M=M(\sum_i a_i-a)=M E(K-I),\qquad
D_M=M(F_2^{1/M}-F_1^{1/M}+a/4)
=M E[I(2^{-A}-1/2)^2].
$$

The subtraction removes the cell's blank contribution $b/4$. These diagnostics include multiple independent payments in the same cell. They are generally positive even under the ideal model.

Let $Z$ be a vector of independent Poisson variables with target means $\tau_i$ summing to $t$. Define

$$
b_* = e^{-t/M},\quad r_i=b_*\tau_i/M,\quad
h=M[1-b_*(1+t/M)],\qquad [x]_+=\max(x,0),
$$

$$
L=h+M[b_*-b]_++M\sum_i[r_i-a_i]_++2H_M.
$$

In the binary case one can take the smaller of $L$ and

$$
L_2=h+M[b_*-b]_++M\sum_i[r_i-(B_{3-i}^{1/M}-b)]_+ .
$$

Write this choice as $L'$ and use $L'=L$ in general. For $s>0$ set $c_s=(1-2^{-s})/2$. There exists a coupling of the joint report and $Z$ such that

$$
P(\|S-Z\|_1>s)\le
\min\left\{1,\ L'+
\min\left(\frac{\sqrt{MaD_M}}{c_s},
\frac{[1+(M-1)a]D_M}{c_s^2}\right)\right\}. \tag{3}
$$

This bounds agreement at resolution $s$ in the **sum of absolute errors**. It is a statement about distributions, not the actual pairing of two runs or a bound on total variation for exact real-valued amounts. For example, for any set of reports its probability is at most the target probability in its $s$-enlargement plus the bound, and conversely.

## Proof

Write $Z$ as a sum of $M$ independent Poisson vectors of means $\tau_i/M$. Couple one cell to one such vector. Match blanks and single-active-port cells to zero and the corresponding one-count vectors up to the smaller probability for each category. To do this, draw the categories together with their common masses first and fill any remaining probability by coupling the residual laws. Draw amounts conditionally within categories. Do this independently for each cell.

If $s_i=P(K=1,X_i>0)$, uncovered target probability per cell is

$$
h/M+[b_*-b]_++\sum_i[r_i-s_i]_+ .
$$

The sum of the differences $a_i-s_i$ is $E[K 1_{\{K\ge2\}}]\le2E(K-I)$. A union bound gives $L$. With two ports $s_i=B_{3-i}^{1/M}-b$, giving $L_2$.

On matched categories, the sum of absolute discrepancies is bounded by $\sum_\ell I_\ell|A_\ell-1|$. For $A\ge0$,

$$
|2^{-A}-1/2|\ge c_{|A-1|},\qquad c_x+c_y\ge c_{x+y}\quad(x,y\ge0).
$$

Thus a discrepancy greater than $s$ on matched cells implies $\sum_\ell V_\ell>c_s$ with $V_\ell=I_\ell|2^{-A_\ell}-1/2|$. Cauchy–Schwarz gives $E V_\ell\le\sqrt{aD_M/M}$. The sum has expectation at most $\sqrt{MaD_M}$ and, by independence of the original cells, second moment at most $[1+(M-1)a]D_M$. Apply Markov to the sum and its square, and add the probability of any unmatched cell. This proves (3).

If the full comparison holds at all dyadic depths, $Ma\to t$, $H_M\to H$, $D_M\to D$ by expansion of the roots. Under the target identities $H=D=0$, $h\to0$, $b_*=b$ and $M[r_i-a_i]_+\to0$. Taking $M\to\infty$ at each fixed $s>0$ proves equality of the laws, for example by testing bounded Lipschitz functions. This also explains why agreement at one finite depth need not give an exact identity.

## Costs of departures

If the direct and split records admit a coupling with probability at most $\eta$ of discrepancy larger than $\rho$, glue the couplings conditional on the split vector. Add $\eta$ to the bound and use tolerance $s+\rho$ for the direct record. If the actual joint cell law is within total variation $\gamma$ of an independent product with identical factors, an extra $\gamma$ covers this replacement. Use moments of the product sum, or widen each moment interval by $\gamma$ before taking roots if only the actual sum is measured. Agreement of a few moments cannot establish either replacement error. Calibrating the comparisons is separate work.

Take outward intervals on the five binary observables, then use monotonicity of the roots on $[0,1]$ and choose adverse endpoints term by term. Include any input uncertainty by maximizing over the allowed target strengths. Negative diagnostics beyond uncertainty reject the cell model. For the ideal 70/30 target at $t=1$, $M=4096$, $s=.2$, (3) gives .0037635 with exact inputs, .0250421 at simultaneous input radius .00001 and .217021 at radius .0001. At .001 it gives one. These are **upper bounds on mismatch in one possible coupling**, not observed failure rates. Five averages in $[0,1]$ would need $\lceil\log(10/.01)/(2\delta^2)\rceil$ independent runs by a union of two-sided Hoeffding bounds for statistical radius $\delta$ alone. At .0001 this is over 345 million. A targeted test of one particular fault is much cheaper.
