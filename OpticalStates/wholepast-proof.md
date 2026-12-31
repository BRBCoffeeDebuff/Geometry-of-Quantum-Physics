# A posterior identity and a sharp stability problem

[Reader](wholepast.md) · [Checks](wholepast-check.md) · [Literature and protocol](wholepast-protocol.md)

## One conditional use

Let $x\in[0,1]$ be the early squared share. Put $a=(1/5,4/5)$, $b=(4/5,1/5)$, the later probe's report vectors conditional on the excitation being early and late respectively. Expose the entire late reserve. Define
$$
 w_y=x a_y+(1-x)b_y,\qquad u_y=x a_y/w_y,\qquad
 Tf(x)=\sum_y w_y f(u_y).
$$
The same notation acts on a family of probability laws. Use a fixed early meter with response $K_x$. Assume the switch cannot change its marginal. The **extra** assumption is that when the late switch is on, the earlier report given $y$ has distribution $K_{u_y}$. Together these give
$$
 K_x=(TK)_x . \tag{1}
$$
This is a necessary consistency equation. Conversely if (1) holds, the joint law $w_y K_{u_y}$ has the desired marginal and conditionals. A joint probability table does not by itself give an apparatus. The usual diagonal probe satisfies the condition for the early occupation tests in [58M](earlierrecord-proof.md). Conditioning on a later result is generally more subtle for invasive or phase-sensitive tests.

Iterate (1) mathematically. The resulting $X_n$ is a bounded martingale starting at $x$, with transitions $x\to u_y$ of probability $w_y$. The expected value of $\sqrt{X_n(1-X_n)}$ shrinks by the factor $\sum\sqrt{a_y b_y}=0.8$ per step by substitution. The limit therefore lies at the endpoints almost surely, with probability $x$ at one. This is the [usual posterior concentration mechanism](wholepast-protocol.md).

If the laws are weakly continuous at the endpoints on a metric record space, testing (1) with bounded continuous observables and passing to the limit gives $K_x=(1-x)K_0+xK_1$. For a reading $Z\in[0,1]$ with $E_{K_x}Z=x$, endpoint continuity follows from Markov's inequality. This fixes the two endpoint laws as well, hence **the reading is Bernoulli with parameter $x$**. The same argument works without all the conditional laws if their one-step mixture agrees with $K_x$.

Without any boundary control, take binary probabilities $1/2+(1/5)\cos(2\pi\log_4(x/(1-x)))$ on the interior with arbitrary endpoints. The odds shift by factors four or one fourth, so (1) holds identically even though the rule is nonaffine. This example lacks calibration. Without conditional sufficiency, $Z=x$ independent of the later sign at fixed preparation is causal, calibrated and generally fractional.

## A sharp finite-error version

Continue with a calibrated $[0,1]$ meter. Use $H(z)=2\min(z,1-z)$ and $f(x)=E_{K_x}H(Z)$. This score is dimensionless, one at the midpoint and zero at either endpoint. Suppose
$$
 d_{\rm TV}(K_x,(TK)_x)\le\epsilon
$$
at every $x$, where TV is the supremum over events. Equivalently the laws admit a joint construction with correct early and sign marginals and **average** conditional TV error at most $\epsilon$. The forward implication couples the proposed marginal $(TK)_x$ to $K_x$ with minimal mismatch and keeps the sign paired to the first draw. The reverse follows by convexity. This equivalence concerns probability laws, with no independent verification of the mechanism.

By concavity and bounded range, $0\le f\le H$ and $f\le\epsilon+Tf$. For any bounded stopping time $\tau$ of the mathematical iteration,
$$
 f(x)\le E_x[H(X_\tau)+\epsilon\tau].
$$
Iterate the inequality until stopping. Truncation extends it to integrable $\tau$. The argument needs only this one observable's one-sided discrepancy, weaker than TV. Call the infimum over bounded stopping times $V(x)$. It obeys
$$
 V=\min(H,\epsilon+TV)
$$
where $TV$ here denotes the transition operator acting on the value function. Indeed the finite-horizon recursion starts at $H$ and decreases to this limit. At $\epsilon>0$ the value is concave since it is the infimum of affine risks for fixed observation and decision policies. To see this, draw an auxiliary binary hypothesis with prior $x$ and generate independent labels from $a$ or $b$. The posterior has exactly our transitions. Terminal cost $H$ is the optimal conditional risk for a wrong-decision cost of two. For any fixed decision tree the initial expected risk is linear in the prior weights. This uses a [standard sequential testing construction](wholepast-protocol.md), without presuming an actual hidden early outcome. Also $V$ is symmetric by exchanging hypotheses and labels.

**Attainability.** Take a meter with probabilities
$$
 K_x(0)=1-x-V(x)/2,\quad K_x(1/2)=V(x),\quad K_x(1)=x-V(x)/2.
$$
These are nonnegative and calibrated. Since $X$ has unchanged mean, the TV discrepancy equals $|V(x)-(TV)(x)|$. Concavity makes this difference nonnegative, and the recursion bounds it by $\epsilon$. Thus the maximal mean score is exactly $V$. For $\epsilon=0$ the binary law suffices and the infimum is zero.

## A closed expression at half input

Odds multiply by four or its reciprocal. On the ladder $x_j=4^j/(1+4^j)$ the optimal continuation region is symmetric and central. On the lower half $H-V$ is convex, nonnegative and zero at zero, so its zero set there is an initial interval. Waiting costs at least $\epsilon$, ensuring stopping near the ends for positive $\epsilon$. Starting at $j=0$, the optimal rule is immediate stopping or the first visit to $\pm k$. Equality in the recursion throughout the interior verifies this by stopping the bounded value process with accumulated costs. The exit time is integrable, since $2k$ consecutive moves of a specified sign have uniformly positive probability.

At exit the loss is $h_k=2/(1+4^k)$. Given the early auxiliary hypothesis, a step has mean $3/5$. The chance of exiting on the wrong side is $h_k/2$ by symmetry and the posterior at exit. Hence the mean final lattice position is $k(1-h_k)$ and the expected duration is $k(1-h_k)/(3/5)$ by stopped summation. Thus
$$
 \boxed{V(1/2)=\inf_{k\ge0,\ k\ {\rm integer}}\left[h_k+\frac53\epsilon k(1-h_k)\right].}
$$
At $\epsilon=0.01$ the minimum occurs at $k=4$, yielding $0.07392996\ldots$. The upper bound then requires comparing just seven interior shares $x_{-3},\ldots,x_3$ and controlling mean calibration at the two boundary shares. The mean duration 6.615 is a mathematical coefficient, not a delay prediction.

For any $0<c\le1/2$, the chance of $Z\in[c,1-c]$ is at most $V/(2c)$, capped at one. The three-point construction saturates the midpoint bound. The score alone gives no probability limit for a deviation of unspecified size away from the endpoints.
