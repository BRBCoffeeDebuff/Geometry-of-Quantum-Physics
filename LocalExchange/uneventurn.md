# 92G · Why uneven spacing cannot close the gap

[Index](README.md) · [Prior work and test design](uneventurn-protocol.md) · [Program](uneventurn.py) · [Data](uneventurn-data.csv) · [Settings](uneventurn-menus.csv) · [Perfect signs](uneventurn-perfect.csv) · [Limits](uneventurn-limits.csv) · [Replay](README.md#replay)

**Try to defeat the previous example by choosing irregular angles.** With a finite list, a sufficiently large number of photons can bring the phase back arbitrarily close to its starting direction at every angle in that list. More angles can make the necessary pulse very bright. The distinction matters when we want a statement with no upper limit on brightness.

For example, with a 35% monitor and 95% correct guesses, a source with no single-photon component needs a click rate at least .51975 with continuous uniform rotation. With **any finite menu** it can get arbitrarily close to .28206 or below. A reference able to read superpositions of widely separated photon numbers is allowed. These deliberately difficult alternatives test the assumptions of a proof. We have not built them.

![Near returns for irrationally spaced choices and the limit on what a finite menu can certify at two efficiencies.](uneventurn.png)

## An exact ceiling for every finite collection of choices

Keep [92F's model](wholeturn.md). For a distribution of phase settings $\mu$ define $L_\mu(d)$ to be the infimum of the click probability over all sources with zero single weight and readers achieving sign advantage at least $d=2P-1$, $0\le d\le1$. Use an exactly uniform efficiency $\eta$ or optimize under its guaranteed lower bound. Put $b=\eta(2-\eta)$ and
$$
 f(d)=\frac{1-\sqrt{1-d^2}}{2}.
$$
Then $\sup_{\mu\ {\rm finite}}L_\mu(d)$ is precisely the **lower convex boundary** of $f$ and the additional point $(1,b)$. This is [92F's formula](wholeturn.md) with $a=1/2$. For the uniform circle the function is $bd$. At .35 the finite supremum is just $f$.

**Upper bound for $d<1$.** Define $\gamma_n=\sum_j w_j e^{in\theta_j}$. Average the state with amplitudes $\sqrt{1-z}$ on vacuum and $\sqrt z$ on a total of $n\ge2$ photons, exactly one in the shifted path. Only the off-diagonal terms depend on the sign. The available advantage is $2|\gamma_n|\sqrt{z(1-z)}$, by diagonalizing the two-by-two difference. The click probability is $[1-(1-\eta)^n]z$.

There are arbitrarily large $n$ with $|\gamma_n|$ arbitrarily close to one. Subtract one reference angle and divide by $2\pi$. For $m$ remaining angles place the first $Q^m+1$ multiples of this vector modulo one into $Q^m$ equal boxes. Two share a box. The difference $1\le n\le Q^m$ brings every relative angle within $2\pi/Q$ of zero modulo a turn. The magnitude is at least $\cos(2\pi/Q)$ for sufficiently large $Q$. Either such integers grow without bound along a subsequence or a fixed one is an exact period and its multiples suffice. This is [Dirichlet's simultaneous approximation theorem](uneventurn-protocol.md). Countably many atoms work too for this step, by first retaining mass arbitrarily close to one.

Take $z=f(d/|\gamma_n|)$ along that subsequence. The click cost tends to $f(d)$. A perfectly informative two-photon strategy costs $b$. Mixing is permitted. The different strategies may use an independent orthogonal memory flag, or distinct total occupations outside the chosen large-number pair. This proves the upper boundary. Conversely the equally spaced menus in [92F](wholeturn.md) have lower boundaries tending to the stated function. This proves the supremum, with no assertion of attainment by a particular menu.

## Even perfect discrimination can be handled for finite choices

A mere near return cannot guarantee zero error. Here is a separate construction for the endpoint $d=1$. Let $z_1,\ldots,z_m$ be all distinct phase ratios $e^{i(\theta_i-\theta_j)}$, including one and conjugate pairs. Find arbitrarily large $N>m+1$ with $z_j^N\to1$ simultaneously. Solve
$$
 1-z_j^N+\sum_{k=2}^{m+1} a_k z_j^k=0 \quad(j=1,\ldots,m).
$$
The fixed matrix is an invertible Vandermonde matrix times nonzero row factors. The unique coefficients are real by conjugation and tend to zero. Assign occupation probabilities proportional to the absolute coefficients of this polynomial, including the constant and the degree-$N$ term. Realize the sign of each coefficient by even or odd shifted occupation in that total sector. There is no degree-one term. In a coherent superposition the inner product between **any** positively encoded rotated wave and **any** negatively encoded rotated wave vanishes by construction. Their spans are orthogonal, so a single receiver works without learning the angle. Vacuum probability tends to one half and click probability tends to one half. The two-photon alternative gives the other endpoint. This completes the finite-menu claim.

For a countable dense set with positive weights and exact perfect discrimination the situation can change. The inner product function is continuous by absolute summability. Vanishing on every phase difference forces it to vanish on the circle, and hence its constant coefficient, the vacuum probability, is zero. The same conclusion holds with a purifying reference. The cost is then at least $b$ without singles. Perfect discrimination is a singular endpoint.

## Numerics and limits

Run **python3 -B LocalExchange/uneventurn.py** in the [pinned environment](README.md#replay), seed 92007. [Weighted phase lists](uneventurn-menus.csv) and [direct averages](uneventurn-data.csv) agree with the Fourier expressions to $10^{-8}$. For four irregular angles the best return through 10000 photons was at 4109. Searching to 100000 did not improve it. At 308551 the magnitude reached .99996706. In the [perfect-answer construction](uneventurn-perfect.csv) even that number still cost .67416, far from the limiting half. The finite linear systems can be poorly conditioned. The exact argument uses an unbounded subsequence, not extrapolation from the grid.

[Cost curves](uneventurn-limits.csv) include settings where the two-photon strategy lowers the convex boundary. The result concerns worst cases over unrestricted preparations, with an arbitrary reader. A fixed brightness budget, a restricted phase reference, or an additional calibrated measurement can materially change it. Uniform sampling from a finite digital list by itself cannot be substituted for the continuous guarantee.
