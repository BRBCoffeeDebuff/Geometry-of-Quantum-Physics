# 79B · One pattern of four pulses

[Index](README.md) · [Prior work and test design](turnthepair-protocol.md) · [Program](turnthepair.py) · [Data](turnthepair-data.csv) · [Exact certificate](turnthepair-proof.csv) · [Scan](turnthepair-scan.csv) · [Controls](turnthepair-controls.csv) · [Binary flags](turnthepair-counts.csv) · [Sizes](turnthepair-trials.csv) · [Replay](README.md#replay)

**One pattern of four light pulses is enough, provided we can turn it every way.** Draw two dots on a globe, one for each of the pulses we want to compare. Draw an arrow from the second dot to the first. Mark the two ends of a diameter parallel to this arrow. Those two new dots are the auxiliary pulses from [79A](closepulse.md).

Randomly use the first pulse or the negative end of the diameter. In a second list use the second pulse or the positive end. Choose the proportions so the two lists have the same average position on the globe. We ask whether the same detector event has the same rate on both lists, in every orientation of the picture.

![The two lists have a common mean. The responses hardest to detect change at the best separation, where angular degrees 2 and 8 give the same signal.](turnthepair.png)

If the test holds exactly, the rate must have the usual **constant plus slope** form on the globe. Pin one pole to certainty and its opposite to zero and this becomes the ordinary squared projection probability. No intermediate choice of the two dots' separation has a blind spot. The dots must be distinct and cannot be opposite.

For noisy tests the best choice **in this family** uses the main pulse about **72.77%** of the time and its auxiliary about **27.23%**. Under the same mean square criterion the worst signal factor rises from .30924 for the [earlier square](../Fields/square.md) to .76530. These factors compare squared differences. They are not success probabilities.

## What has to be assumed

Fix a normalized pair of orthogonal optical modes, one action and a pulse with complex coordinates $a,b$ satisfying $|a|^2+|b|^2=1$. The input sphere is
$$
 n=(2\operatorname{Re}\bar a b,2\operatorname{Im}\bar a b, |a|^2-|b|^2).
$$
It describes wave settings up to common phase. Keep all other accessible data fixed. A unitary two-mode mixer acts by a rotation of this sphere. Assume a Borel probability $f(n)\in[0,1]$ for a single fixed event, independent of the recipe beyond the selected pulse. Random choice is a private coin, the total action is the same for all four alternatives, and every launch counts.

Let $s$ be the sine of the projective angle between the main pulses, half their Euclidean distance on the sphere. In a convenient orientation put $r=\sqrt{1-s^2}$,
$$
 x=(r,s,0),\qquad y=(r,-s,0),\qquad z=(0,1,0).
$$
The normalized difference of the two lists' probabilities at rotation $R$ is
$$
 D_s f(R)=\frac{f(Rx)-f(Ry)-s[f(Rz)-f(-Rz)]}{1+s}.
$$
Since $x-y=2sz$, the lists have the same mean vector and hence the same mean coherence operator. **Equality of event rates on these lists is an independent physical premise.** In standard quantum mechanics $P_n=(I+n\cdot\sigma)/2$ and $\operatorname{Tr}(E P_n)$ has the required form for any fixed effect $0\le E\le I$. The converse below determines that form without starting with an effect. It does assume the two-mode sphere, private randomization and reproducible preparation.

## Why no intermediate distance fails

Use uniform probability on the sphere and uniform rotations. Write $f_l$ for the degree-$l$ spherical harmonic component and $\Pi f=f_0+f_1$. Expanding the square, the rotation average of a product at two dots separated by a dot product $t$ contributes $P_l(t)\|f_l\|_2^2$ at each degree, with $P_l$ the Legendre polynomial. This follows by averaging around one dot as in [26S](../Fields/square-proof.md#the-rotation-identity). Here $x\cdot y=c=1-2s^2$ and $x\cdot z=-y\cdot z=s$. Thus
$$
 \|D_s f\|_2^2=\sum_{l\ge0}\lambda_l(s)\|f_l\|_2^2,\qquad
 (1+s)^2\lambda_l=2(1-P_l(c))+
 \begin{cases}0&l\ \text{even},\\4s^2-8sP_l(s)&l\ \text{odd}.\end{cases}
$$
Degrees zero and one disappear. At any other degree a zero multiplier would require every spherical harmonic of that degree to give zero difference on the displayed dots. Indeed its averaged square would vanish and the harmonic is continuous. This is the [known rotation criterion](turnthepair-protocol.md) applied to a signed combination.

There is a short way to rule this out. Let $s=\sin\alpha$, $0<\alpha<\pi/2$. All four dots lie on the equator, at angles $\alpha,-\alpha,\pi/2,-\pi/2$. Equatorial restrictions of degree $l$ include a nonzero multiple of $\sin(m\phi)$ whenever $1\le m\le l$ and $l-m$ is even. In the associated Legendre formula the $m$th derivative of $P_l$ at zero is then nonzero. Half the unnormalized contrast for this sine is
$$
 \sin(m\alpha)-s\sin(m\pi/2).
$$
For every even $l\ge2$ use $m=2$ to get $\sin(2\alpha)>0$. For every odd $l\ge3$ use $m=3$ to get $4s(1-s^2)>0$. This proves positivity for every finite higher degree. The Legendre polynomials at fixed interior arguments tend to zero, as also follows from the integral estimate below. Both parity subsequences therefore have strictly positive limits for fixed interior $s$.

Consequently
$$
 \|D_s f\|_2^2\ge \lambda(s)\|f-\Pi f\|_2^2,\qquad
 \lambda(s)=\inf_{l\ge2}\lambda_l(s)>0 .
$$
The best possible constant is the infimum shown. Add a sufficiently small real harmonic of a single degree to $1/2$ to stay within the probability interval. Even pole calibration does not rule out single-degree tests. Add $\epsilon\operatorname{Re}(n_1+i n_2)^l$ to $(1+n_3)/2$ with $|\epsilon|\le1/4$. Its magnitude is at most $(1-n_3^2)/4$.

**Every orientation versus almost every orientation.** Zero integrated defect proves $f=\Pi f$ almost everywhere. Suppose equality holds at every rotation. For $g=f-\Pi f$, average the identity with $Rx$ fixed, writing $T_t$ for the circular average at dot product $t$. This gives
$$
 g=(T_c+sT_s-sT_{-s})g
$$
pointwise. Apply it twice. Each resulting two-step circular average has a density relative to sphere area. The final dot product from two steps $a,b$ is $ab+\sqrt{(1-a^2)(1-b^2)}\cos\phi$ with uniform $\phi$, and azimuth is uniform. The square root is positive. A function vanishing almost everywhere averages to zero in every such term. This proves equality everywhere for bounded Borel responses. A single modified point defeats any claim from mean square error alone. At $s=0$ or $1$ the lists are identical and every function passes.

If $f(n)=a_0+b_0\cdot n$ with probability bounds, then $|b_0|\le\min(a_0,1-a_0)$. Values one and zero at $\pm n_0$ force $a_0=1/2$, $b_0=n_0/2$. Without this calibration, many effects pass. With average rather than pointwise equality even a prescribed pair of poles can be exceptional.

## Best separation for this criterion

The unique best distance and its mean square factor are
$$
 z_*=\frac{13-\sqrt{13}}{78},\qquad
 s_*=\sqrt{\frac{1-\sqrt{1-4z_*}}{2}}=.37424303909034\ldots,\qquad
 \lambda_*=\frac{12s_*^2(1-s_*)}{1+s_*}=.76529848230806\ldots .
$$
The main dots are about $43.955^\circ$ apart on the sphere. The following proof includes all angular degrees. The scan in the figure stops at degree 100 and plays no role in the certificate.

1. **Upper bound near the best distance.** On $[.37,.38]$ degree 2 increases and degree 8 decreases. With $z=s^2(1-s^2)$ their difference satisfies
$$
 (1+s)^2(\lambda_8-\lambda_2)=132z(1-5z)(39z^2-13z+1).
$$
The two curves meet at $s_*$. Their smaller value is therefore maximized there.
2. **Elsewhere a weaker degree is enough.** The consecutive intervals with endpoints $0,.37$ and $.38,.445,.46,.60,.85,1$ cover the complement of that central interval. In order, degrees $2,8,14,6,4,2$ are strictly below .765 on their respective intervals. The [rational certificate](turnthepair-proof.csv) checks the signs after multiplying through by the positive denominator. To reproduce a check, substitute $s=L+(H-L)t$ into the polynomial needed to be positive. If $c_j$ are its power coefficients of degree at most $n$, its Bernstein coefficients are $\sum_{j\le i}c_j\binom{i}{j}/\binom{n}{j}$. Their minimum is a lower bound on $[0,1]$. The table also checks both derivative signs.
3. **At the optimum no higher degree does worse.** The remaining degrees 3 through 23 except 8 exceed .77 throughout $[.37424,.37425]$, by the same rational calculation. For $l\ge24$, the Laplace integral for Legendre polynomials gives
$$
 |P_l(t)|\le\frac1\pi\int_0^\pi |t+i\sqrt{1-t^2}\cos\phi|^l\,d\phi
 \le \sum_{k=0}^{12}\binom{12}k t^{24-2k}(1-t^2)^k\binom{2k}k4^{-k}.
$$
The first integral tends to zero by dominated convergence. The last bound uses that the modulus is at most one and integrates its 24th power. It increases with $|t|$ by the integral representation. At .727 it is below .242, and at .38 below .175, enclosing the arguments $c,s$ throughout the central interval. Direct substitution gives $\lambda_l>.79$ for both parities. This proves the optimum, without an angular cutoff.

## Testing and limitations

**A real circle can miss an entire harmonic.** At $s=1/2$ on just the displayed circle, $f(\phi)=.5+.4\cos(6\phi)$ passes all in-plane rotations. Both sine multipliers vanish. The sphere test rejects a degree-six departure. Testing only finitely many orientations also misses an arbitrary change off the measured dots.

**What an instrument would do.** For each independent random rotation send four pulses, two drawn independently from each list. Use binary flags for a fixed record event. For each pair take the first list flag minus the second, then multiply the two independent differences. Conditional on the rotation, the product has expectation $(D_s f)^2$. Squaring just one observed difference instead can give about .49 even when the required answer is zero. The method assumes no inter-trial drift, no cue beyond the pulse and independent sampling of both lists and repetitions.

As a sizing example, allow a fixed reproducible bias of at most .001 per signed mean, absorb all preparation and readout systematics into it, and take a root mean square departure from the affine fit of at least .10. At $s_*$ the expected product is at most $.001^2$ under exact affinity and at least $(\sqrt{.76529848}\cdot .10-.001)^2$ under that departure. A threshold halfway between, .00374001106 approximately, and 988,220 independent groups of four would bound either sampling tail by .001 using Hoeffding on $[-1,1]$. Reject equality above the exact midpoint. For the earlier optimal square the same conservative calculation requires 6,218,038 groups. The [other sizes](turnthepair-trials.csv) are diagnostics. These are hypothetical sizes with a chosen bias allowance. The bias requires independent calibration of the *probabilities*, including mixer errors and control leakage. Small angle errors alone are insufficient for an unrestricted reader. No prospective decision or additional risk budget has been allocated.

Run **python3 LocalExchange/turnthepair.py** in the [recorded environment](README.md#replay), seed 79002. Order 8 integration misses the squared harmonic signal by up to .02481. Orders 16 and 32 agree with the analytic value below $10^{-12}$. Across seven separations and degrees 0 through 12, the random orientation error was below .00098 on 100,000 draws. [Separate coin and flag simulations](turnthepair-counts.csv) include degrees 1, 2 and 8. The exact sign checks use rational polynomial arithmetic.

**Assessment.** This gives a more sensitive test than a rotating square under the stated criterion. It replaces an arbitrary choice of matching mixtures by a fixed shape but retains every spatial orientation on a *state* sphere. Standard quantum mechanics gives the forward prediction immediately. Nothing here explains the physical equality of the two lists or fixes an individual event or its action. How much of the rotation control can be replaced by actual evolution in time?
