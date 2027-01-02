# 82C · One diversion and two transmissions

[Index](README.md) · [Prior work and test design](oneturntwice-protocol.md) · [Program](oneturntwice.py) · [Data](oneturntwice-data.csv) · [Fits](oneturntwice-fit.csv) · [Controls](oneturntwice-controls.csv) · [Pairs](oneturntwice-pairs.csv) · [Unequal](oneturntwice-unequal.csv) · [Trials](oneturntwice-trials.csv) · [Replay](README.md#replay)

**Two uses of the same splitter give an unusually short route to a counting law.** Send the larger output through the splitter again. Choose a transmission of about 61.8%. Its square is the remaining 38.2%, so a wave sends equal average intensity to the directly diverted port and the twice transmitted port.

Ask for more than equal averages. Suppose the two ports have the same histogram at every accessible sharp input, the splitter can be reused knowing only how much reached it, and variance per incoming amount never increases with amount. Then there are just two possibilities. Either every division is smooth and deterministic, or every accessible amount is a whole number of equal steps and the division law is binomial at this setting.

![Two paths of equal intensity and a three-unit meter that matches their mean and variance but misses the full histogram](oneturntwice.png)

The argument assumes neither a list of particles nor the value of their action. **The price is in the noise assumption.** If even one preparation fluctuates, that assumption already forbids arbitrarily weak sharp inputs. A theory of real light still has to explain why those sharp inputs would be unavailable. Ordinary weak coherent beams have small *mean* action and need not have sharp small action.

## Assumptions in operational terms

Let $D\subset[0,\infty)$ be a measurable set of accessible amounts at one frequency, including zero. A sharp input of action $x\in D$ splits into nonnegative jointly readable amounts $A$ diverted and $R=x-A$ transmitted, in $D$ almost surely. Use a measurable response law for each $x$. Capture all the action. Unmeasured storage, extra inputs and path-dependent losses require their own model.

1. The next transmission $B$, given the preceding amounts, has the same law as a fresh transmission with input $R$. This is a physical sufficiency assumption about the scalar amount. The incoming state may in reality carry more information.
2. For every such input, $A$ and $B$ have the same **marginal** law. No exchange symmetry of the joint law is required.
3. For positive accessible amounts, $v(x)/x$ is nonincreasing, where $v(x)=\operatorname{Var}(A\mid x)$. This is an inequality on the whole preparation class. We do not specify a noise coefficient, nor require equality initially.

One may take the first two assumptions to define a composable splitter model and test it on two uses. The conclusion covers only the accessible class. A finite list of tested sizes cannot establish closure on an unmeasured continuum. The geometrical reason to try this setting is that one squared wave gain is the square of the other. That equality of gains alone supplies no equality of distributions.

## Derivation

### The mean follows from the two paths

Write $P f(x)=E[f(R)\mid x]$ and $e(x)=x$. Equality of the two means implies $P^2e=e-Pe$. Thus for any fixed $x$ the sequence $u_k=P^ke(x)$ satisfies $u_{k+2}=u_k-u_{k+1}$ with $u_0=x$ and $0\le u_k\le x$. The characteristic roots are $q=(\sqrt5-1)/2$ and $-1/q$. Boundedness excludes the second. Consequently $ER=qx$ and $EA=px$ with $p=1-q=q^2$. The argument iterates a kernel identity on the closed input class. It needs only the two-use experiment at each input. If $v$ vanishes everywhere this already gives the smooth solution.

### Where a step first appears

Suppose $v(x_*)>0$. Since $0\le A\le x$ and $EA=px$,

$$
 0\le v(x)\le pq x^2,\qquad
 v(x)=pq x^2 \ \Longleftrightarrow\ A\in\{0,x\}\ \text{almost surely}.
$$

Indeed the slack is $E[A(x-A)]$. For every positive accessible $x\le x_*$ the noise ordering gives $pq x\ge v(x_*)/x_*>0$. Thus $d=\inf(D\setminus\{0\})>0$. Any accessible amount between $d$ inclusive and $2d$ exclusive must go entirely to one side. Two nonempty outputs would need at least $2d$. On such amounts $v(x)/x=pq x$ increases strictly, so at most one exists. By the definition of the infimum there is one, and it is $b=d$.

Every larger amount splits into two positive outputs with positive probability. Otherwise its noise per amount would exceed that at $b$. By induction on $\lfloor x/b\rfloor$, every accessible amount is an integer multiple of $b$. On any genuine split the two children are at most $x-b$ and hence by induction are whole amounts. Their sum is $x$.

### Why the allocation is binomial

Work in these units. At one step the mean fixes the Bernoulli law. Suppose the allocation law is binomial on all smaller accessible inputs. For input $n\ge2$ use $I=A/b$, $J=B/b$ and let $z=\Pr(I=0)$. Then $z<q$ because the mean is $np$ and some genuinely interior split occurs. Conditional on $I=i>0$, $J$ is binomial with $n-i$ trials and probability $q$ by the induction assumption. When $i=0$ the second use has the transmitted law of the original input, the reflection of the unknown diverted law.

Let $(i)_r$ denote the falling factorial. Set $\Delta_r=E(I)_r-(n)_r p^r$. The first two orders $r=0,1$ agree. If the lower orders agree for some $2\le r\le n$, the difference in $E(n-I)_r$ from the binomial value is $(-1)^r\Delta_r$, by the leading coefficient. The conditional rule gives

$$
 E(J)_r=q^r E(n-I)_r+z\left(E(n-I)_r-q^r(n)_r\right).
$$

The binomial reference gives $E(n-I)_r=(n)_r q^r$, so after subtraction and using equality in law,

$$
 \Delta_r=(-1)^r(q^r+z)\Delta_r.
$$

But $q^r+z<q^2+q=1$. Every difference vanishes. The finite triangular system of factorial moments determines the probabilities, proving

$$
 \Pr(A=kb\mid x=nb)=\binom nk p^k q^{n-k}.
$$

This also fills every lower level whenever a level $n$ is accessible. Conversely the binomial law has constant noise per amount $pq b$ and repeated independent thinning gives $q^2=p$. Both conclusions including the variance scale are exact. The value of $b$ remains arbitrary under rescaling. For any sharp noisy preparation, $b=v(x)/(pq x)$.

## Attempts to disprove it

**Matching two moments fails.** On inputs through three units keep the conventional rule below three, but add $0.025(-1,3,-3,1)$ to the four binomial probabilities at three. This preserves normalization, mean and variance. With the same scalar law at the second gate the two histograms have total variation 0.14471. The all-three probabilities differ by 0.0361784. The probability of three in the last port is the square of the probability that the first port gets zero.

**Memory defeats the path test.** Give the second splitter the original parent tag. At input three, take a uniform number $U$ and use quantiles of the altered law at $U$ and $1-U$ for $I,J$. These sum to at most three as the [joint table](oneturntwice-pairs.csv) verifies. Equivalently the tagged device samples the second output from the corresponding conditional distribution. All observed target marginals now match, including the same noise per amount across the three inputs, but reuse on a fresh smaller amount has a different response.

**The noise order matters.** A whole-pulse router sending any accessible $x$ to the small side with probability $p$ passes the repeated path identity at every real size with $v(x)/x=pq x$. Or take independently routed distinguishable sizes one and $\sqrt2$, each available at most once. Their sum identifies which sizes remain, so the amount is sufficient and the two paths match. The [noise order fails](oneturntwice-unequal.csv) and there is no common positive lattice.

**Numerical checks.** An [independent nonlinear search](oneturntwice-fit.csv) directly minimized the marginal discrepancy on the probability simplex, with six starts at each integer size through ten. The smallest residual fit at each level agrees with enumerated counts and a matrix-exponential wave calculation to $10^{-9}$. Four of the 60 starts instead approach nearly unsplit routers within $10^{-9}$ marginal residual while missing the count probabilities by over 0.43 in at least one entry. These fits are retained. The equations without the noise restriction really admit such extreme solutions. See [probabilities](oneturntwice-data.csv) and [controls](oneturntwice-controls.csv).

## An instrument comparison

Prepare three equal optical units with vacuum in unused inputs, verify the splitter independently by power and mode overlap, and read all three outgoing energies on each launch. Match differential losses and gain, verify linearity and include every trial. For the single registered contrast, score +1 if the direct port receives all three, −1 if the twice transmitted port does, and zero otherwise. Use independent starts. At 28,148 launches reject equal marginal rates if the sum is at least 510. Hoeffding's bound for the midpoint gives size and miss probability at most 1% against the specified alternative. [Simulations](oneturntwice-trials.csv) at seed 82003 reproduce the separation. Classification errors, initial-state contamination, and a mismatch between transmission squared and reflection require a calibration allowance. If the attainable null mean rises or the alternative mean falls, recalculate with the smaller gap. A null at this one contrast cannot verify the other assumptions.

Run `python3 LocalExchange/oneturntwice.py` in the [replay environment](README.md#replay). In conventional quantum optics the creation operator transforms into the sum of two outgoing creation operators with amplitude magnitudes $\sqrt p,\sqrt q$. Expanding the normalized $n$th power gives the binomial law in one line. A deterministic classical wave passes the smooth branch. A classical model of independently routed equal pieces passes the packet branch. The inverse argument removes the assumed numerical step and unlimited spatial subdivision. It replaces them with sharp preparations, exact lossless reading, scalar reuse, equal-path statistics and noise ordering. It does not supply a microscopic cause of the noise or a measurement record. Next ask whether the conclusion can travel to other angles without repeating the noise restriction.
