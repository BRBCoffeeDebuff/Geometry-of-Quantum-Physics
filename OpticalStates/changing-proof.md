# 44F · What survives if only the average is conserved?

[Explanation](changing.md) · [Screen](changing-protocol.md) · [Reproduction](changing-check.md)

Use [44E](divider-proof.md), but allow the distribution of the total to change. Measure in units of the equality scale. Write $q=1-p$. Equality requires, in the interior,

$$
 P_p(dx,dy)=p^x q^y\,\rho(dx,dy),\qquad \rho=2^{x+y}P_{1/2}. \tag{1}
$$

The derivation of the square identity and of this tilt uses only the integrated mean and empty endpoints. It does not require a common total law. We will keep the stronger condition $E_p S=\mu$ for all settings. Here $S=X+Y$. We retain the same regularity and positivity assumptions.

## A bounded counterexample to allocation

Flip a coin of success probability $p$. After failure, continue to a total of two flips. After success, use a fair independent auxiliary bit to decide to stop immediately or take two more flips. Report successes and failures. The probabilities of totals one, two and three are $p/2,q,p/2$. The mean is two. Every terminal path contributes a constant times $p^x q^y$. All conclusions below on equality for regular normalized tilts apply. In particular the average share in port one is $p$.

Nevertheless conditional on total one at any interior setting the only outcome is $(1,0)$. It should occur with conditional probability $p$ for a binomial splitter. This example has no fractional readings and a hard upper bound. It breaks conditional allocation by letting a result influence the total.

## A fractional counterexample

The following is a family of probability laws. No assertion of a passive apparatus is made. Fix $0<\alpha<1$, integer $k\ge2$. Set

$$
 c_n=(-1)^{n-1}{\alpha\choose n}>0,\quad
 \sum_{n\ge1} c_n q^n=1-p^\alpha,\quad F_n=\sum_{j=1}^n c_j .
$$

The sum at $q=1$ follows by monotone convergence. Each extension by $d$ more trials below means choose the adjacent nonnegative integers with probabilities giving mean $d$ and append that number of independent Bernoulli trials of parameter $p$. This leaves the branch probability unchanged. It preserves (1) because the new powers just add the new successes and failures. Only the original success and failure amounts plus those increments are recorded.

1. Start with all length $k$ binary strings with ordinary Bernoulli weights. If the first $k-1$ entries are not all successes, extend by $\alpha$ trials in the sense above. Leave the string of $k-1$ successes followed by one failure unchanged.
2. Replace the all-success string of weight $p^k$ by one fractional atom $(k+\alpha,0)$ with weight $p^{k+\alpha}$ and countably many branches $(k,n)$ with weights $p^k c_n q^n$. Total weight is unchanged.
3. Extend branch $(k,n)$ by $d_n=\alpha F_n/c_n$ trials. The fractional atom gets no extension.

The change in mean from the replacement alone is
$$
 p^k\left(\alpha p^\alpha+\sum_{n\ge1} n c_n q^n\right)
 =\alpha p^{k-1+\alpha}.
$$
The extensions in steps 1 and 3 contribute respectively
$$
 \alpha(1-p^{k-1}),\qquad
 \alpha p^k\sum_{n\ge1} F_n q^n=\alpha p^{k-1}(1-p^\alpha).
$$
Thus $E_p S=k+\alpha$ identically. At 0 the total is $k$ or $k+1$ with probabilities $1-\alpha,\alpha$. At 1 the total is exactly $k+\alpha$. All endpoint amounts reach the required port. For every $p>0$ the probability of a fractional total is $p^{k+\alpha}$. The extra terms in steps 1 and 3 are essential to constant mean.

### Cost and regularity checks

The series of weights is continuous in total variation up to the endpoints. For example the total mass of branches with $n>L$ is at most $\sum_{n>L}c_n$ uniformly. Truncating to finitely many continuous atom weights suffices. Hellinger continuity follows. On compact interior intervals the $q^n$ factor suppresses all powers of $n$, and $d_n=O(n^{1+\alpha})$ by the gamma ratio for $c_n$. Thus first and second derivatives of the probabilities sum absolutely and locally uniformly, and the square-root derivatives converge in $L^2$ locally. Merging duplicate outcomes preserves their common score. The same arguments are immediate for the bounded tree.

Differentiate the normalization in (1) once to get $E_p X=p E_p S$. Differentiate twice to obtain, with $Z=X-pS$,
$$
 E_p\left[\frac{Z^2}{p^2 q^2}\right]
 = E_p\left[\frac{X}{p^2}+\frac{Y}{q^2}\right]
 = \frac{E_p S}{pq}.
$$
The Fisher score is $Z/(pq)$. Hence **both cost densities** in 44E equal $E_p S$ even pointwise inside. The endpoint integral is finite. The stronger version using local centered ceilings is fooled too if only the mean is conserved.

### The price of large readings

For any preassigned finite moment order $r\ge1$, choose $k>1+(r-1)(1+\alpha)$. Then $\sup_p E_p S^r<\infty$. Indeed $c_n=O(n^{-1-\alpha})$, the extension never exceeds $d_n+1$, and the tail contribution is bounded for $p>0$ by a constant times
$$
 p^k \sum_{n\ge1} n^{(r-1)(1+\alpha)} e^{-pn}
 =O\left(p^{k-1-(r-1)(1+\alpha)}\right)
$$
near zero by an integral comparison. Thus a bound on any **finite list** of moment orders, without specifying their values, need not imply integer readings. This is a different counterexample for different orders. It does not conserve all those moments.

## A sufficient tail condition for whole readings

**Proposition.** Suppose (1) is normalized at every interior $p$ and $\sup_{0<p<1}E_p S^r<\infty$ for every positive integer $r$. Then both readings are whole in the units of (1). A fixed hard cap suffices. This result does not require the mean to be constant.

Here is the short argument for bounded $S$. Suppose by induction that below or at $j$ the only possible first readings are integers $0,\ldots,j$. This is automatic for $j=0$. The remainder
$$
 R_j(p)=1-\sum_{i=0}^j p^i\int_{x=i}(1-p)^y\,d\rho
 =\int_{x>j} p^x(1-p)^y\,d\rho
$$
is analytic at zero by boundedness and finite $\rho$. The last expression is $o(p^j)$ by dominated convergence. Therefore $R_j=O(p^{j+1})$. Any positive mass in $j<x<j+1$ contradicts that bound by Fatou's lemma after division by $p^{j+1}$. This proves the induction. Repeat at the other endpoint for $y$. Closedness of the integer lattice and continuity give the endpoints.

For unbounded $S$, only two modifications are required.

1. On any strip $x\le B$ the measure $\rho$ has finite moments of $y$ of every order including zero. On $L\le y<2L$ for dyadic $L\ge2$, evaluate (1) at $p=1/L$. The factor is bounded below by a constant times $L^{-B}$. Thus the strip integral of $y^r$ there is at most a constant times $L^{B+r-m}$ using the uniform $m$th moment. Choose $m>B+r$ and sum the geometric series. The bounded rectangle is immediate from $P_{1/2}$. Hence $R_j$ has at least $j+1$ continuous right derivatives at zero by differentiation of each fixed slice. This suffices in place of analyticity.
2. The contribution with $j<x<j+1$ is $o(p^j)$ as before by strip finiteness. To bound $x\ge j+1$, choose $0<\epsilon<1/(j+1)$. The probability with $y>p^{-\epsilon}$ is $O(p^{m\epsilon})=o(p^j)$ by taking $m$ large. On the rest compare the weights at $p$ and $p^\epsilon$. Their ratio is at most
$$
 p^{(1-\epsilon)(j+1)}
 \left(\frac{1-p}{1-p^\epsilon}\right)^{p^{-\epsilon}}
 =o(p^j).
$$
The parenthesized power stays bounded as $p\downarrow0$. Integrate against the normalized comparison law. Now the same Taylor and positivity argument applies for every $j$.

In particular no **single** fractional example above with fixed $k$ has all orders uniformly bounded. The proposition constrains support only. The bounded stopping tree still disproves binomial allocation. A cap on incident action is relevant only if the physical meter cannot add action from some other reservoir.
