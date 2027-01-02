# 79E · Painting the answer on a sphere

[Index](README.md) · [Prior work and test design](hiddenplans-protocol.md) · [Program](hiddenplans.py) · [Data](hiddenplans-data.csv) · [Fits](hiddenplans-fit.csv) · [Finite problems](hiddenplans-finite.csv) · [Curve](hiddenplans-curve.csv) · [Samples](hiddenplans-trials.csv) · [Replay](README.md#replay)

**Take a globe of possible settings. Before a setting is chosen, paint every point either yes or no.** Mix many such globes. Suppose that, at every height, the fraction painted yes is exactly the familiar quantum probability. How close can each individual painting come to the simple geometry of that average?

A uniform random horizontal cut works for the frequencies. So does the familiar Kochen–Specker rule, which paints a tilted hemisphere. I expected the hemisphere to win the second test. It loses if opposite points need not have opposite answers on each globe. **Keep the cuts near the poles. Replace the middle 81.65% of cuts by suitably tilted hemispheres.** That mixture is optimal for the measure below.

![Cost of each spherical cap, the lower envelope, and the minimum reached by mixing cuts and hemispheres](hiddenplans.png)

For example, at height .4, the lower polar cuts contribute about .09175. The hemispheres contribute about .60825. The upper cuts contribute zero. The answer rate is .7, exactly as for either familiar rule. One ordinary measurement gives no way to tell these accounts apart.

## Question and limits

Use the settings of [79B](turnthepair.md) with uniform probability area $d\sigma$ on the unit sphere. A random instruction $\lambda$ chosen independently of the setting gives a jointly measurable binary answer $f_\lambda(n)$. Require
$$
 E_\lambda f_\lambda(n)=p(n)=(1+n_3)/2.
$$
The standard calculation is the squared overlap with the north pole. The corresponding classical intensity fraction has the same formula. Turning that fraction into one yes or no is the extra problem. A random tape drawn in advance can encode private randomness, but counting the complexity of the resulting instructions is a choice.

Let $\Pi$ be orthogonal projection onto constants and linear functions of $n$. Minimize
$$
 C=E_\lambda\int(f_\lambda-\Pi f_\lambda)^2\,d\sigma .
$$
This measures the part invisible to a separate affine fit on each globe. The fit may go outside $[0,1]$, reaching $[-.25,1.25]$ for a hemisphere. This loss is useful because [79B](turnthepair.md) bounds the response of the rotated comparison to those remaining modes. It is neither an energy nor a measured probability. Using the actual physical rate $p$ in place of $\Pi f_\lambda$ makes the whole exercise trivial. The answer becomes $\int p(1-p)d\sigma=1/6$ for **every** ensemble.

## Sharp lower bound

Write $a=\int f\,d\sigma$ and $b=\int n f\,d\sigma$ for one instruction. Orthogonality gives $\Pi f=a+3 b\cdot n$ and squared error $a(1-a)-3|b|^2$. At fixed yes area $a$, the largest possible $|b|$ is $a(1-a)$. Take the height axis along $b$ and put all the yes area at the greatest heights. Exchanging any misplaced part for equal area above the cut improves the integral strictly. Height is uniform on $[-1,1]$, so the cut is $t=1-2a$ and the integral is $(1-t^2)/4$. The zero vector case satisfies the bound directly. Thus
$$
 \|f-\Pi f\|_2^2\ge c(t)=\frac{1+2t^2-3t^4}{16}.
$$
Only spherical caps attain equality up to null sets, including the empty and full cases. With $a=1/2$ on each draw this already gives $1/16$, attained by the established cosine distribution of hemisphere normals in [32F](../Receivers/hemisphere-proof.md). Opposite answers at antipodal settings imply this balance. An equator can be split by a fixed lexicographic sign convention.

Arbitrary painting areas cannot be chosen freely. For $0\le x\le1$, put $q=\Pr(a>x)$. Integrate the simultaneous occurrence of yes and $a>x$ in either order. Since $p(n)$ is uniform on $[0,1]$ under area,
$$
 E(a-x)_+\le\int\min(p(n),q)d\sigma-xq
 =q(1-x)-q^2/2\le(1-x)^2/2.
$$
The right side is $E(U-x)_+$ for uniform $U$ on $[0,1]$. Also $Ea=EU=1/2$. Consequently $EH(a)\ge EH(U)$ for any continuous concave $H$. Indeed, piecewise linear concave functions are affine minus positive sums of these hinges, and approximate $H$ uniformly.

Put $h=\sqrt{2/3}$. Use $H(a)=\min\{1/16,c(1-2a)\}$. It is flat for $|1-2a|\le h$. On both outside pieces its second derivative is $1-9(1-2a)^2<0$ and at the joins the slope drops. Hence
$$
 C\ge\int_0^1\min\{1/16,c(t)\}\,dt
 =\frac{4-h^3}{60}=.0575944824\ldots .
$$

## How to attain the bound

Start with a uniform threshold $T$ on $[-1,1]$, answering yes if $z=n_3>T$. This $T$ is a dimensionless height local to this construction. Choose $0<k\le1$. Whenever $|T|\le k$, discard the threshold and draw a new hemisphere. We must recover the conditional rate $\operatorname{clip}((1+z/k)/2,0,1)$ of the discarded instructions.

Draw $t$ on $[0,k]$ with cumulative probability $t\sqrt{1-k^2+t^2}/k$. Write $u=\sqrt{1-k^2+t^2}$ and $s=\sqrt{k^2-t^2}$. Use normal $v=(s\cos\phi,s\sin\phi,u)$ with uniform independent azimuth and answer yes if $n\cdot v>0$.

For fixed $t$, in $|z|<s$ the azimuthal yes fraction is
$$
 \frac12+\frac1\pi\arcsin\frac{zu}{s\sqrt{1-z^2}}.
$$
It is zero below and one above that band. Apart from null endpoint draws this is an absolutely continuous function with derivative $u/[\pi(1-z^2)\sqrt{s^2-z^2}]$ inside the band and zero outside. Average its nonnegative derivative by Tonelli. With $D=\sqrt{k^2-z^2}$, inside $|z|<k$ the result is
$$
 \frac{1}{\pi k(1-z^2)}\int_0^D\frac{1-k^2+2t^2}{\sqrt{D^2-t^2}}\,dt
 =\frac{1-k^2+D^2}{2k(1-z^2)}=\frac1{2k}.
$$
The value at zero is one half, which proves the clipped rate including its endpoints. This uses only the sign of a dot product after the draws. At $k=1$ the normal height has cumulative probability $u^2$, the cosine law. At $k=0$ keep every threshold. The total cost is
$$
 C(k)=k/16+\int_k^1 c(t)\,dt .
$$
The endpoints give $1/15$ and $1/16$ respectively. At $k=h$ the pointwise cheaper pieces give exactly the lower bound. The optimum includes instructions which fail individual antipodal complementarity. If reversing the setting literally only renames two outputs on the same device, enforce that complementarity and keep the hemisphere solution.

## What would show up

For the four-pulse comparison of [79B](turnthepair.md), apply its inequality at $s_*$ separately to each instruction and average. With rotations uniform,
$$
 E_{\lambda,R}|D_{s_*} f_\lambda(R)|^2\ge .76529848\,C\ge .04407696.
$$
This bound need not be sharp for the four-pulse statistic. The order of averaging matters. At each orientation $E_\lambda D_{s_*} f_\lambda=0$. A detector with fresh instructions every time reports the latter average. Claiming an observed discrepancy from the former would be erroneous.

## Reproduction and challenges

Run `python3 -B LocalExchange/hiddenplans.py` in the [pinned environment](README.md#replay). The [azimuth integral](hiddenplans-data.csv) uses 12, 48 and 192 quadrature nodes at six cuts, including near joins. The finest error is below $2\,10^{-14}$. [Direct sign trials](hiddenplans-trials.csv) at seed 79005 use 150,000 draws per ensemble, reused across test heights. The largest discrepancy is .002974 or less, with marginal standard error at most .00130. Uniform sampling of $t$ instead of the derived density misses by .03628. The [least squares checks](hiddenplans-fit.csv) use up to 262,147 directions, including three noncap controls. These directions are quadrature points.

[Finite linear programs](hiddenplans-finite.csv) enumerate every binary instruction on 6 through 12 settings, with matching primal and dual values to $10^{-9}$. On one eight-setting menu even the antipodal fit has effectively zero residual. Finite menus can completely miss the continuum obstruction. The [cost scan](hiddenplans-curve.csv) checks the integral on a second grid. No detector data entered any test.

**Decision.** The exact optimum is conditional on the loss and the space of permitted answers. Opposite labeling, action moved, information and affine residual impose different requirements. This construction explains a limitation of deterministic models. It gives no dynamical reason to select one instruction or supply one action unit.
