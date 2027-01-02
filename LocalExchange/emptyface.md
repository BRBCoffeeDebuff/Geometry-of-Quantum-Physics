# 84Y · Why an empty balance is different from a dark wave

[Index](README.md) · [Prior work and test design](emptyface-protocol.md) · [Program](emptyface.py) · [Data](emptyface-data.csv) · [Direct solves](emptyface-checks.csv) · [Rotation](emptyface-trials.csv) · [Replay](README.md#replay)

An account can fall to zero at a constant rate. A wave's intensity is the square of an amplitude. To spend its last fraction at a constant rate the amplitude has to move ever faster. This breaks the most literal physical reading of [the straight path](outward.md).

For example, if intensity is proportional to the time left, amplitude is proportional to its square root. The path has finite length, but the integral of **squared** speed contains the integral of one over the time left. It diverges. Adding a phase rotation cannot reduce that cost.

![The integrated squared speed grows with each decimal place of resolution. A second test shows the fraction approaching zero during a real rotation with random real or complex initial amplitudes.](emptyface.png)

The first result below also applies if there is hidden machinery steering the wave. The second applies to ordinary smooth evolution of the whole complex state. They have different assumptions and different ways of failing.

## 1. A bound from time spent near zero

Normalize the complex amplitudes $z_i$ to one and write $x_i=|z_i|^2$, $n=m-1$. Use a uniform initial simplex point and the [84X](outward.md) exit distribution. Assume absolutely continuous trajectories to their finite contact time and keep every trial. At positive shares the squared speed of the ray is

$$
 \|\dot z\|^2-|\langle z,\dot z\rangle|^2
 =\sum_i\frac{\dot x_i^2}{4x_i}
   +\sum_i x_i(\dot\phi_i-\sum_j x_j\dot\phi_j)^2,\qquad
 z_i=\sqrt{x_i}e^{i\phi_i}.
$$

Substitution gives the identity where the phases are defined. The lower bound from the positive terms remains valid by projecting out the global phase and using $|\dot x_i|\le 2\sqrt{x_i}|(\dot z_\perp)_i|$. For $i\dot z=H z$ with $H$ in angular frequency units, ray speed is the instantaneous standard deviation of $H$. This is an integrated squared-speed constraint in the chosen units, with no universal conversion to physical action or heat.

The test needs only the one-coordinate occupation measures
$$
 \mathbb E\int_0^\tau f(x_i(s))ds=\int_0^1 f(r)w_i(r)\,dr .
$$

Under 84X, $w_i(r)=(1-r)^{n-1}$ since the still-active density is uniform with total mass $e^{-ns}$, and each initial coordinate has density $n(1-r)^{n-1}$. For any trajectories with the same initial and terminal laws, the expected signed flow past a level $0<r<1$ is

$$
 J_i(r)=\Pr(X_i\le r)-\Pr(Y_i\le r)
 =(r-p_i)(1-r)^{n-1}.
$$

Indeed the final share $Y_i$ is zero with probability $p_i$ and otherwise a coordinate of the uniform remaining face, equal to 1 in the binary case. For any bounded test function $f$ the chain rule for its primitive, then averaging, gives $\mathbb E\int f(x_i)\dot x_i ds=\int f(r)J_i(r)dr$. One may first take continuous tests and extend by approximation where the integrals are finite.

**Sharp cutoff inequality.** For $0<\epsilon<1$,

$$
 K_\epsilon=\frac14\sum_i\mathbb E\int_{x_i>\epsilon}
   \frac{\dot x_i^2}{x_i}\,ds
 \ \ge\ \frac14\sum_i\int_\epsilon^1\frac{J_i(r)^2}{r\,w_i(r)}\,dr .
$$

Expand the nonnegative integral of $(\dot x_i-h(x_i))^2/x_i$ on this range, then maximize the resulting lower bound over $h$ by taking $J_i/w_i$. Bounded truncations and monotone convergence justify the formula if the optimum is unbounded. A missing density with nonzero current has infinite cost. For the original occupation the optimum is $h(r)=r-p_i$ and **the straight motion attains equality at every cutoff**. This argument requires no autonomous drift and no joint survivor density.

Consequently
$$
 K_\epsilon\ge\frac14\sum_i\int_\epsilon^1
  (r-p_i)^2(1-r)^{n-1}\frac{dr}{r}
 =\frac{\sum_i p_i^2}{4}\log(1/\epsilon)+O(1).
$$

The 60/30/10 coefficient is .115. Each additional decimal place costs asymptotically .26480 in these units. At cutoffs $.01,10^{-6},10^{-12}$ the straight means are .29568, 1.34878 and 2.93757. A bounded occupation density near the empty face would still force divergence, since $J_i(0+)=-p_i$. Finite mean squared speed integrated to exit requires enough time close to zero that $\int_0^c dr/[r w_i(r)]$ is finite for sufficiently small $c$. A single trace of exit times says nothing by itself about that density.

Every smooth drift of 84X has the stronger pathwise problem. At an ordinary exit through face $i$, $\dot x_i\to-p_i$, so the individual ray cost diverges with coefficient $p_i/4$ in the logarithm of the inverse cutoff. The curved drift preserves this leading term. In the triangle its excess comes from the tangential part $u$. Conditional on $x_i=r$, the other two coordinates split $1-r$ uniformly, so $\mathbb E[u_i^2\mid r]=4r^2(1-r)^2/3$ and $\mathbb E[u_i\mid r]=0$. Its excess is $\int_\epsilon^1 r(1-r)^3dr\to1/20$.

## 2. A full complex phase makes an exact zero difficult

Take instead any smooth time-dependent regular flow on the complex unit sphere or ray space, with a full-dimensional absolutely continuous initial distribution. Exact extinction of component $i$ requires two real numbers to vanish. That set is a smooth submanifold of real codimension two. Invert the flow from each such point at each possible time. The resulting map to initial states has domain of dimension at most the state dimension minus one. Its image has zero volume, by the lower-dimensional smooth image theorem or locally Lipschitz charts. Take countably many finite time intervals and finitely many ports. The probability of **ever** hitting an exact zero is zero.

The same proof works for a regular enlarged system with a volume density and codimension-two target. An initially blank auxiliary coordinate, an initial state constrained to a lower-dimensional surface, feedback programmed separately for each launch or a singular flow can invalidate that premise. For example a known occupied mode can rotate into a blank mode completely. A measured real quadrature crossing zero is only one condition. Stochastic paths with no square-integrable velocity need a different treatment.

**A measurable control.** Apply a complete real two-mode rotation over angles $[0,\pi]$ to a normalized uniform complex pair $(a,b)$. The least first-port intensity is the smaller eigenvalue of the real two-by-two Gram matrix of $a,b$ as plane vectors. Its trace is 1 and determinant $\operatorname{Im}(\bar a b)^2$. Since $2\operatorname{Im}(\bar a b)$ is a uniform Bloch coordinate on $[-1,1]$,

$$
 \Pr(\min |a\cos s+b\sin s|^2\le\epsilon)=
 2\sqrt{\epsilon(1-\epsilon)},\qquad 0\le\epsilon\le1/2.
$$

At $10^{-4}$ only 2.00% approach that close. For a common phase times a real pair the probability is one, even at zero. No claim that every regular flow has this particular near-zero law. At fixed cutoff a coherent field experiment can determine the Gram matrix from three calibrated intensities and use its smallest eigenvalue. Count every pair, propagate matrix errors by the operator norm, and bound all ambiguous decisions both ways. With 10,000 independent trials the 95% Hoeffding half-width for the one selected rate is .01359. Exact extinction is not experimentally certifiable with finite precision.

## Reproduction and verdict

[Marginal quadratures](emptyface-data.csv) use 48 and 96 nodes on log intensity. The samples integrate the straight term by the path primitive $(x-p_i\log x)/4$ with the coordinate clipped below the cutoff. For the triangle they add a separate estimate of the mean tangential term from the same uniform initial samples. These are mean estimators, not sampled curved trajectories. [Independent trajectory checks](emptyface-checks.csv) integrate both fields with two tolerances and quadrature on dense output, locating cut crossings directly. Refined discrepancies are below $10^{-10}$ between the two solves. [Rotation control](emptyface-trials.csv) uses singular values on 524,288 draws per ensemble, observing .019918 at $10^{-4}$ for the complex pair. Seed 8425, [replay](README.md#replay).

**Reject the identification of the 84X balances with ordinary smoothly draining wave intensities.** The finite share-space cost in 84X coexists with divergent wave-speed cost. The auxiliary surface of the [time-history calculation](../ActionScale/boundary-proof.md) supplies no mechanism to pay it. Next remove the occupation premise. Can a different clock and a different approach to the same faces retain the full label and endpoint statistics at bounded ray speed?
