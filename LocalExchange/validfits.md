# 79G · What two calibration points force

[Index](README.md) · [Prior work and test design](validfits-protocol.md) · [Program](validfits.py) · [Data](validfits-data.csv) · [Area](validfits-spatial.csv) · [Samples](validfits-trials.csv) · [Near calibration](validfits-near.csv) · [Replay](README.md#replay)

**A straight line through noisy readings can predict more than 100%. A real probability cannot.** We gave every possible hidden yes/no rule its own closest physically allowed probability, then checked the average calibration. The answer changed twice.

| Requirement on each fit | Smallest mean squared error | Construction |
|---|---:|---|
| Unrestricted straight line on the sphere | .05759448 | [79E](hiddenplans.md), 81.65% hemispheres |
| Every prediction is a probability | .07457524 | 75.24% hemispheres with the remaining cuts near the poles |
| Also require opposite fitted rates to sum to one | .08333333 | Hemispheres alone suffice |
| Require valid fits with the right average at both poles | .16666667 | Every instruction must use the same fit |

All four rows reproduce exactly the same average **binary answers**. The last row checks the separate, fitted rates as well. In a simulated example of row two the fitted north pole rate was about .827 even though the binary answer there was always yes. That error is large enough to change the physical interpretation.

![Effect of fixing the intercept, with lower and upper bounds when mean pole calibration is slightly relaxed](validfits.png)

## Why two readings can erase the entire advantage

As in [79E](hiddenplans.md), take uniform settings $n$ on the two-mode sphere and binary instructions $f_\lambda$ drawn independently of the setting, with $E f_\lambda(n)=p(n)=(1+n_3)/2$. Allow a different fitted rate $q(n)=x+y\cdot n$ on each draw. Validity is exactly $|y|\le\min(x,1-x)$. The criterion is $L=E_\lambda\int(f_\lambda-q_\lambda)^2\,d\sigma$.

If $E q(e_3)=1$ and $E q(-e_3)=0$, boundedness makes both equalities true for almost every instruction at once. Then $x=y_3=1/2$ and no other component of $y$ can remain. Thus $q=p$ and $L=\int p(1-p)d\sigma=1/6$. This is the familiar extremality of a sharp quantum effect in elementary geometry. It does **not** force each deterministic instruction to be affine. It only eliminates freedom in calibrated affine surrogates.

For a pure splitter $q=(1+n\cdot r)/2$ with $|r|=1$, a simpler identity links the fit to [79F](movetheanswer.md). Since $f$ is binary, $|f-q|-(f-q)^2=q(1-q)$. The left absolute difference is the direct transfer needed to place one whole unit in the winning pad, if $q$ really is the incoming share. The spherical mean of $q(1-q)$ is $1/6$. Consequently **squared loss equals direct motion minus one sixth**. Perfect alignment makes that motion one third. The cost of the best pure splitter is one quarter.

## Optimizing with the calibration removed

For one instruction write $a=\int f d\sigma$ and $b=\int n f d\sigma$. The loss is
$$
 a-2ax+x^2+|y|^2/3-2b\cdot y.
$$
At fixed $a$, align $y$ with $b$ and use $|b|\le a(1-a)=B$ by [79E](hiddenplans.md). A cap attains this bound. When $x=1/2$ the best slope length is $\min(3B,1/2)$. The resulting loss is decreasing in $B$, hence at least $1/12$, attained by the familiar hemisphere model with $y$ half its normal.

With arbitrary $x$, complement both the fit and the answer if necessary so $a\le1/2$. Reflecting $x>1/2$ to $1-x$ cannot increase the loss. At given $s=|y|$ choose $x=\max(a,s)$. Up to $s=a$ the objective decreases since $3B\ge a$. At larger $s$ set $x=s$ and minimize the quadratic. This gives $s=\min(1/2,3a(2-a)/4)$, so the cap loss is
$$
 g(a)=\begin{cases}
 a-3a^2(2-a)^2/4 & a\le 1-1/\sqrt3,\\
 1/3-a(1-a) & 1-1/\sqrt3\le a\le1/2 .
 \end{cases}
$$
Use symmetry for $a>1/2$. The first piece has curvature $-6+18a-9a^2\le0$. It starts at zero and ends above $1/12$. Thus its crossing $a_*=.12379124009\ldots$ of $1/12$ is unique on that piece. The second piece stays at or above $1/12$. Truncating $g$ from above at $1/12$ gives a concave function on the full interval. Apply the hinge bound from 79E. Using that note's clipped hemisphere mixture at $k=1-2a_*$ attains the bound for every setting in the mean, with the fitted slopes just calculated. In particular
$$
 \min L= k/12+2\int_0^{a_*}g(a)\,da=.07457523889\ldots .
$$

## How close must the calibration be?

Suppose the **average fitted** error at each pole is at most $\epsilon$ with $0\le\epsilon\le1/2$. Keep the binary rates exact. With $d=1/2-y_3$, we have $Ed\le\epsilon$, $|x-1/2|\le d$ and $|y_\perp|^2\le d$. Expand the loss about $p$. Dropping the nonnegative quadratic leaves a possible saving at most
$$
 2 E[(a-1/2)(x-1/2)+(b_3-1/6)(y_3-1/2)+b_\perp\cdot y_\perp].
$$
The first two terms including the factor two cost at most $\epsilon$ and $5\epsilon/6$ by $|b|\le1/4$. Since $E b_3=1/6$, $E|b_\perp|^2\le1/16-1/36=5/144$. Cauchy–Schwarz gives
$$
 L\ge \max\{.07457523889\ldots,\ 1/6-\sqrt{5\epsilon}/6-11\epsilon/6\}.
$$
The square-root order cannot be improved. Draw a [cosine hemisphere](../Receivers/hemisphere-proof.md) with normal $v$ and transverse azimuthal unit vector $u$. Take $x=1/2$ and $y=(1/2-\epsilon)e_3+\sqrt{\epsilon(1-\epsilon)}u$. This is a pure splitter. Here $b=v/4$ and $Ev_3=E|v_\perp|=2/3$ by integration with density $2v_3$ on $[0,1]$. Direct substitution gives
$$
 L=1/6+\epsilon/3-\sqrt{\epsilon(1-\epsilon)}/3.
$$
At one percent pole error this is .136834. This is an example, not a sharp finite-error solution.

## Reproduction and decision

Run `python3 -B LocalExchange/validfits.py` in the [pinned environment](README.md#replay). [Constrained optimization](validfits-data.csv) agreed in loss to $3\,10^{-15}$. The [area scan](validfits-spatial.csv) through 300,001 points had maximum final cap discrepancy below .000016 and includes two noncaps. [Direct trials](validfits-trials.csv) use seed 79007 and 210,000 draws per ensemble with common instructions across the tested heights. A separate adaptive integral of the numerical fits agrees to $10^{-8}$. [Nearly calibrated controls](validfits-near.csv) pair the simulated directions and decisions. The unrestricted hemisphere fit reaches $-.25$ and $1.25$, a deliberate failed control.

An ordinary quantum effect predicts the probabilities directly. A classical analyzer predicts the same fractions, with no instruction to move them. Requiring that each hidden answer carry its own good probability fit adds structure that is unnecessary for either calculation. Unless a receiver actually exposes these fractions before it transfers action, no calibration of the final yes/no counts can certify the surrogate premise. **Keep the motion test, retire the fit as a physical selection principle.**
