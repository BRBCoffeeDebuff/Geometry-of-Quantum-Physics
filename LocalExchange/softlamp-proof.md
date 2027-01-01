# 78F · Why a gradual response cannot improve the best count

[Question and search record](softlamp-protocol.md) · [The three-port reduction](threeports.md) · [Research index](README.md)

**Picture.** Increasing the chance of lighting a lamp helps when both other lamps would stay dark. It hurts when just one of them would light. At an optimum we can therefore ask, for each local brightness, which of these situations is more common. The answer forces a single transition in any hypothetical response that outperforms the best sharp threshold.

## Statement

For any fixed positive semidefinite three-by-three coherence matrix and fresh Haar unitary common to all internal shapes, let the three marks be independent conditional on the incident actions and precommitted variables, with the same nondecreasing success function of each port's own action. Then
$$
 \Pr(\text{exactly one mark})\le 6/7 .
$$
This is sharp. It holds conditional on arbitrary past history provided this entire model, including secrecy of the mixer, holds conditionally. Neither continuity nor a known scale of the function is required.

### 1. A triangle and a hypothetical optimizer

A scalar matrix gives three identical Bernoulli probabilities $p$, so the answer is at most $\max 3p(1-p)^2=4/9$. Otherwise [78A, step 2](threeports.md) gives a mixture of uniform triangles with the three corners removed,
$$
 x+y+z=1,\qquad 0\le x,y,z\le c=1-r,\qquad 0\le r\le1/2 .
$$
Each slice involves the same increasing affine change of coordinate at all ports, so each has some common nondecreasing response $f:[0,c]\to[0,1]$. We may even optimize separately on each slice. The normalized area relative to the uncut simplex is $1-3r^2>0$. The uniform measure is constant times $dx\,dy$ on the allowed domain.

Suppose on one slice the maximum sole probability $S$ exceeds $6/7$. A maximizer exists. From a maximizing sequence of bounded monotone functions extract a subsequence converging on a countable dense set by diagonal selection. Monotonicity gives convergence wherever the resulting monotone limit is continuous. Its countably many jumps have zero probability for every individual coordinate, so bounded convergence gives the maximum.

Write $h=1-f$. Necessarily $h(0+)>2/3$. Otherwise all three firing probabilities are at least $1/3$ almost everywhere. The sole probability is affine in each probability separately, with maximum $4/9$ on the cube $[1/3,1]^3$ by checking its vertices.

### 2. Locate the half-response

Round each probability to a flag at $1/2$, including equality. This is a common hard threshold $t$ in the coordinate, up to null sets. Whenever the rounded answer is wrong (zero or several marks), the true conditional sole probability is at most $1/2$. To see this, on $[0,1/2]^3$ or any box with two probabilities in $[1/2,1]$ and the third in $[0,1]$, check the vertices as above. If $e$ denotes the hard failure rate then $S\le1-e/2$. Thus $e<2/7$.

We need the following consequences of this coarse estimate,
$$
 \boxed{r<t<3c/4}.
$$
A constant rounded answer is excluded. For $t\le1/3$, [78B](quietpair.md) gives at least $1/3$ multiples. For $t\ge1/2$ the three passing corners are disjoint up to null sets and
$$
 e=\frac{1-3(1-t)^2}{1-3r^2}.
$$
Here $e<2/7$ requires $r<1/\sqrt{24}$ and $t<1-\sqrt{5/21}$, sufficient for the displayed claim.

For the remaining interval $[1/3,1/2]$, the two little error areas in [78B](quietpair.md) give
$$
 (1-3r^2)(e-2/7)=
 B(t,r)=21(t-3/7)^2-1/7+6r^2/7-6(r-t)_+^2 .
$$
If $r\ge t$, this expression is concave in $r$ on $[t,1/2]$. The endpoint quadratics $B(t,t)$ and $B(t,1/2)$ have respective minima $1/119$ and $1/35$. Hence $r<t$. If also $t\ge3c/4$, we have $r\ge 1-4t/3$ and the positive-part term is zero. Substituting the smallest such $r$ in the remaining terms gives a quadratic of minimum $13/3311>0$. This again contradicts $e<2/7$. The claimed location follows.

### 3. What improvement is allowed at an optimum?

For another nondecreasing response $v$ consider $(1-\epsilon)f+\epsilon v$ for $0\le\epsilon\le1$. Differentiation at zero is ordinary polynomial differentiation. By symmetry the first variation of $S$ is a strictly positive constant times
$$
 \int_0^c (v(x)-f(x))G(x)\,dx,\qquad
 G(x)=\int_{I_s}\big[3h(y)h(s-y)-h(y)-h(s-y)\big]\,dy,
$$
where $s=1-x$ and $I_s=[\max(0,s-c),\min(c,s)]$. The bracket is the probability of no other mark minus that of exactly one other mark. At the maximum the integral must be nonpositive for **every** such $v$. We use this inequality only in feasible monotone directions.

### 4. A single transition on the upper interval

On $r\le x\le c$ we have $I_s=[0,s]$. Write $H(s)=\int_0^s h(y)\,dy$. For $s>0$, $H(s)>0$ and the sign of $G$ is the sign of $3R(s)-2$, where
$$
 R(s)=\frac{\int_0^s h(y)h(s-y)\,dy}{H(s)} .
$$
This ratio is nonincreasing, and can equal $2/3$ for at most one $s$. Here are details since non-strict monotonicity alone would leave freedom on a plateau.

Give $Y$ density $h(y)/H(s)$ on $[0,s]$. Then $R(s)=\mathbb E h(s-Y)$. For $0<u<s$,
$$
 \Pr(s-Y<u)=1-\frac{H(s-u)}{H(s)} .
$$
This probability is one for $u\ge s$. The ratio on the right is nondecreasing in $s$ since $H$ is nonnegative, nondecreasing and concave. Explicitly $H(s)-H(s-u)$ is nonincreasing while $H(s)$ is nondecreasing. Integrate this probability over the initial intervals whose indicators make up $h$ by the layer-cake identity. This proves monotonicity.

For strictness let $a$ be the right end of the positive support of $h$ up to null sets. Fix $s_1<s_2\le c$ with $0<R(s_1)<h(0+)$. If $s_1<a$, positive layer weight has endpoints $0<u<s_1$ because the average is below $h(0+)$. For those endpoints the displayed probability strictly decreases since $H(s_2)>H(s_1)$ and the numerator of the difference quotient $[H(s)-H(s-u)]/H(s)$ is positive at $s_1$ and cannot increase. If $s_1\ge a$, positivity of $R(s_1)$ requires $s_1<2a$. A positive weight of layers has $s_1-a<u\le a$. For these, $H(s_1-u)<H(a)$ and $H(s_2-u)>H(s_1-u)$, with denominator constant. Again the decrease is strict. This covers $R=2/3$ by step 1.

Consequently $G$ can only switch from negative to positive as $x$ increases on $[r,c]$, with no interval of zeros. Let $p$ be the limiting response from below $r$, or zero if $r=0$. Hold the response below $r$ fixed. On the upper interval replace it by $p$ wherever $G<0$ and by one wherever $G>0$, assigning boundary values monotonically. This is a feasible $v$ and gives nonnegative integrand pointwise. Step 3 forces the replacement to agree almost everywhere with $f$. Since $r<t<c$, we have $p<1/2$ (use any point strictly between $r$ and $t$). The switch must be at $t$. In particular **$h$ vanishes above $t$**.

### 5. Why the removed corners cannot sustain a second transition

For $x<r$ we have $s>c$ and $I_s=[d,c]$ with $d=s-c=r-x<t$. The integral of $h$ here is positive and supported up to $t$. Its weighted average of $h(s-y)$ obeys
$$
 \frac{\int_d^c h(y)h(s-y)\,dy}{\int_d^c h(y)\,dy}
 \ \le\ \frac{(2t-s)_+}{t-d}\ <\ \frac23 .
$$
Indeed the second factor is at most one and can contribute only for $y\ge s-t$. This is a terminal portion of $[d,t]$, whose fraction of the decreasing weight $h$ is no larger than its fraction of length. The strict inequality is immediate for zero numerator. Otherwise it reduces to $4t<s+2c$, true by step 2 since $s>c$.

Thus $G<0$ throughout this lower interval. Setting $v=0$ there and leaving the rest unchanged is feasible. Step 3 forces $f=0$ almost everywhere below $r$, hence $p=0$. The maximizing response is now a **hard threshold**, in contradiction to the [sharp hard-threshold bound](threeports.md). This proves the claim. A single occupied wave shape and hard cutoff at three sevenths of its action attain equality. The proof does not require a classification of every equality case.

## Scope and mathematical comparison

The one-coordinate argument uses only elementary integral monotonicity. A follow-up check on 1 January 2027 compared [Saumard and Wellner, Theorem 6.1](https://arxiv.org/pdf/1404.5886#page=27) on Efron's monotonicity theorem for independent log-concave summands. The present decreasing $h$ need not be log-concave. The truncated interval in step 5 is handled separately. We make no claim of precedence for these inequalities.

~~~text
site:arxiv.org Efron monotonicity conditional expectation sum nondecreasing functions log concavity conditional stochastic ordering ratio reversed hazard
site:arxiv.org reversed hazard order decreasing ratio cumulative distribution log concave cdf truncation survival function
site:arxiv.org simplex exactly one stochastic local response independent threshold variational calculus random team monotonic optimal leader selection triad Dirichlet
site:arxiv.org log concave cumulative distribution decreasing density reverse hazard bi-log-concavity theorem
~~~
