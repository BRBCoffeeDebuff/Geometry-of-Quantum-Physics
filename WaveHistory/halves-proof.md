# 27F · Chronological weights and a finite consistency check

[Explanation](halves.md) · [Prior results and comparison fixed before calculation](halves-protocol.md)

## The chronological assumption

Let a local incident field have cumulative calibrated squared norm $x(t)$, nondecreasing from zero to one. Hold its total fixed and known in advance. For disjoint bins with fractions $s_i$, write $S_i=\sum_{j\le i}s_j$. Assume precisely one event per launch and a common distribution function $F$ with $F(0)=0$, $F(1)=1$ for the fraction reached by the event. Thus

$$
 P(i)=F(S_i)-F(S_{i-1}).
$$

Here $F$ is nondecreasing and right continuous. Assume the response cannot distinguish pulse shapes at equal cumulative fraction. This is **stronger than causality**. A device that samples the instantaneous power or keeps track of gaps can violate it. A detector may even use the integrated fourth power with an independently known fourth-power budget, changing which coordinate enters the rule. No change of time origin, global phase or passive relabeling of the same chronological record changes $x$. A physical change of analyzer can change $s_i$.

Conversely, any such $F$ works causally. Preselect a threshold $U\sim F$ and fire on first reaching it. In bins use $S_{i-1}<U\le S_i$. This convention deals with atoms at an edge and skips empty windows. The choice of total is important. Normalizing by an unknown future field would not be a causal prescription. A threshold law and its source of randomness are inputs.

## Two half relations and one scalar check

Set $p=F(1/2)$ and suppose $0<p<1$. Require that inside each half the conditional distribution in its own strength coordinate equals the original distribution. This is equivalent to the unconditional identities

$$
 F(x/2)=pF(x),\qquad F((1+x)/2)=p+(1-p)F(x),\qquad 0\le x\le1. \tag{1}
$$

These are the classical de Rham relations. For fixed $p$, any two bounded solutions differ in sup norm by at most $r=\max(p,1-p)<1$ times that same norm, hence coincide. One solution is the distribution of $\sum_{i=1}^\infty B_i 2^{-i}$ for independent digits with $P(B_i=0)=p$, as follows by conditioning on the first digit. Each depth-$k$ cylinder has probability at most $r^k$, hence no address has an atom, and each open interval has positive probability. Under this law the limiting fraction of zero digits is $p$ almost surely. Under uniform length it is $1/2$ almost surely. Thus a biased law is singular even though its distribution function is continuous and strictly increasing. Assuming any absolutely continuous component would already rule out the bias. A finite experiment cannot distinguish a singular CDF from a sufficiently fine continuous-density interpolation just by measuring a finite list of cuts.

Now require **one** further conditional comparison, asking if three quarters of the first three quarters follows the same rule at that point,

$$
 F(9/16)=F(3/4)^2. \tag{2}
$$

By (1), $F(3/4)=p(2-p)$, $F(1/8)=p^3$ and $F(9/16)=p+(1-p)p^3$. Subtracting gives

$$
 F(9/16)-F(3/4)^2=p(1-p)^2(1-2p).
$$

Hence $p=1/2$. The identity $F(x)=x$ solves (1) and is unique. The same reasoning works if the equations are only required at all dyadic cuts. Induct on grid depth then use monotonicity. In particular every disjoint time bin gets probability $s_i$, including unequal bins. No random mechanism is selected by uniqueness of the distribution.

**Limits of the inference.**

* At $p=0$ a threshold exactly at the end satisfies the unconditional equations. At $p=1$ the equations force $F(x)=1$ for every $x>0$, contradicting right continuity at zero. A discrete device choosing the first nonempty bin can imitate this boundary convention on finite data.
* Remove (2) and any biased digit law survives. Remove the second half relation and $F(x)=x^2$ satisfies the other requirements. Remove the first and choose $F=x$ on the lower half except for an upward triangular bump of height $1/64$ supported on $[1/4,3/8]$, with peak at $5/16$. Extend recursively on the upper half by the second relation at $p=1/2$, with $F(1)=1$. On successive half-sized intervals approaching one this preserves monotonicity and continuity. Equation (2) sees only the unchanged lower values at $1/8$ and $1/2$. The first relation fails, for example at $x=5/16$.
* A finite apparatus testing only multiples of $1/16$ cannot exclude triangular changes strictly inside any one cell, even with exact statistics at the cuts. Shape independence must also be tested across distinct preparations. A single histogram cannot establish it.

## Stability on a grid

Take $K\ge4$, $h=2^{-K}$. Let $\epsilon$ bound each absolute residual of (1) at $x=2jh$ including the endpoints, and let $d$ be the absolute residual of (2). Substitution gives $|F(1/8)-p^3|\le(1+p)\epsilon$. Using the upper-half relation once more and $|a^2-b^2|\le2|a-b|$ on the unit interval gives

$$
 |p(1-p)^2(1-2p)|\le d+(3-p^2)\epsilon.
$$

The statistic loses sensitivity near the endpoints. Measure $p$ directly and keep its uncertainty. For mesh depth $k\le K$ let $D_k$ be the maximum deviation from the identity on that mesh. At either half the bias of its affine rescaling of the identity is at most $|p-1/2|$. Therefore $D_0=0$, $D_k\le rD_{k-1}+\epsilon+|p-1/2|$. Monotonicity between adjacent mesh points gives

$$
 \sup |F(x)-x|\le 2^{-K}+(\epsilon+|p-1/2|)\frac{1-r^K}{1-r}.
$$

The grid bound omits $2^{-K}$. For direct estimation the empirical CDF itself may give a tighter answer. [Refinement table](halves-mesh.csv) checks these inequalities at depths 4 through 12 for the three fixed laws.

## Numerical and instrumental checks

[Generator](halves.py) samples random bits in chronological order or takes a maximum of two fresh independent thresholds. The deterministic comparator counts zero digits in each word or differences the analytic CDF. [Counts](halves-bins.csv) · [Nested sample sizes](halves-tests.csv) · [Held-out unequal cuts](halves-unequal.csv) · [Power](halves-power.csv) · [Plot](halves_plot.py). The maximum cumulative error on the held-out case $p=0.61$ was 0.00241. The smaller samples and this extra diagnostic do not enter the formal decisions.

For the three prespecified samples of $n=100000$, a union bound and the two-sided DKW inequality give simultaneous coverage at least 99% at every cut with

$$
 R=\sqrt{\log(6/0.01)/(2n)}+0.001 .
$$

Assume the systematic bias in each cumulative probability is at most 0.001, separately verified. This budget cannot be inferred just from a bound on intensity error for a singular law. Bracket uncertain cuts with separately measured earlier and later cuts and include timing jitter and rate drift. If that fails, widen the budget or leave the result undecided. Use an independent calibrated classical reference at the same wave settings. Check that source mode and detector response transfer to the excitation level used. Require independent launches and count blanks, late and multiple outcomes. This ideal calculation has no detector losses.

All three residuals change by at most $3R$ because the product of two probabilities is 1-Lipschitz in each argument. The second relation uses $p+(1-p)y$, also 1-Lipschitz separately. Thus the same CDF band covers every test despite its repeated use. Reject the corresponding exact requirement only above $3R=0.0199665$ (rounded). At $p=0.4$ the exact extra discrepancy is 0.0288. For 95% power under the adverse systematic allowance it suffices that

$$
 3\left[\frac{\sqrt{\log 600}+\sqrt{\log 40}}{\sqrt{2n}}+0.002\right]<0.0288 .
$$

This holds at 171,410 launches. Under the exact unbiased instrumentation model at 100,000 launches, direct binomial summation gives power above 0.99999. Sum over $A\sim\mathrm{Bin}(n,0.64)$ records by window 12, then over $B\mid A\sim\mathrm{Bin}(A,0.4384/0.64)$ by window 9 and test $|B/n-(A/n)^2|>3R$. Binomial counts refer to independent repetitions of a launch. Time windows within one launch are mutually exclusive. A null result only constrains these detector alternatives to the stated sensitivity.
