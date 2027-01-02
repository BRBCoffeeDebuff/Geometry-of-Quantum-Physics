# 86W · Stir the original minimum race

[Index](README.md) · [Prior work and test design](stirtherace-protocol.md) · [Program](stirtherace.py) · [Data](stirtherace-data.csv) · [Step counts](stirtherace-trials.csv) · [Exact words](stirtherace-exact.csv) · [Controls](stirtherace-controls.csv) · [Replay](README.md#replay)

Start with all the intermediary's action in one mode. Randomly mix pairs of modes. Read [the original minimum score](../PhaseRouting/README.md) after a specified number of operations. How close are we to a 70/30 decision?

With two modes, one step gives 66.67% first labels. Two give 77.78%. Six give 72.25%. After 81 steps we can **prove** that the first-label rate lies within two percentage points of the intended split, even for other fixed gains or starting waves. The guarantee is conservative. An instrument sensitive to the exact amplitudes could still tell that the mixture is discrete.

![The first-label rate can overshoot. Guaranteed mixing costs grow with mode count.](stirtherace.png)

There is a conditional explanation for the assumed ensemble here. At any fixed positive total action the unique stationary wave law of the [independent pair mixer](mixpairs.md) is uniform. This replaces a distributional postulate by a stochastic dynamical one. It gives neither the random commands themselves nor the selector, the amount of action or a law for producing independent successive records.

## What converges

Take the same $m\ge2$ independent-choice mixer at each step, with fixed command matrices and fixed norm one. Write $\sigma$ for uniform spherical measure. Every command preserves it. Let $r_m<1$ be the [proved norm bound](mixpairs.md).

On any finite space of restricted coordinate polynomials of total degree at most $D$, pullbacks by the commands preserve the space. On its centered part the $L^2(\sigma)$ norm contracts by $r_m^k$ in $k$ steps. Uniform and $L^2$ norms are equivalent there by finite dimension and full support. Thus every polynomial expectation converges to its uniform average, uniformly over starting points. Restricted polynomials in coordinates and conjugates approximate every continuous function on the sphere. The averaging operator is a contraction in the sup norm, so approximation proves weak convergence from every start and uniqueness of the stationary measure, including among initially singular laws. The induced stationary shares are uniform on the simplex. This is an application of established random-walk ideas in the [screen](stirtherace-protocol.md).

For a fixed starting point the law at every finite step is supported on finitely many points. Its total variation distance from $\sigma$ is one. At six steps the binary example has just 512 distinct first shares. A device testing membership in the exact finite support separates these laws perfectly. Consequently the [arbitrary receiver bound](mixpairs.md) cannot be justified by saying that this mixer has been run for a long but finite time from a fixed wave.

## A finite bound uniform in the gains

Let $p_i>0$, $\sum p_i=1$ be fixed independently of the commands. At step $k$ select a minimum of $|z_i|^2/p_i$. Break ties arbitrarily among minima. The uniform reference probability is $p_i$ by the credited [prior result](../RELATED_WORK.md). For each $i$, every start and $0<d<1$,

$$
\left|\Pr(w_k=i)-p_i\right|\le
D_m d+\frac{r_m^k}{2d^{m-1}},
\qquad
D_m=(m-1)\frac{\Gamma(3/2)\Gamma(m)}{\Gamma(m-1/2)} .
$$

This is per label. Its two sides cover the strict and inclusive minimum as well. No numerical lower bound on the smallest active gain is required.

**1. Smooth only the initial wave in the proof.** Replace that point by the uniform distribution in its projective ball of radius $d$ for distance $\sqrt{1-|\langle x,y\rangle|^2}$. The ball has mass $d^{2m-2}$ because the first squared coordinate of a uniform complex vector has the beta $(1,m-1)$ law. The centered density has $L^2$ norm at most $d^{1-m}$. After $k$ steps the adjoint contracts by the same $r_m^k$. Testing any indicator against this density costs at most $r_m^k d^{1-m}/2$ in probability by Cauchy–Schwarz and the variance bound $1/4$. Coupling the original point and its smoothed version with **the same word** preserves their distance.

**2. How often could one comparison reverse?** For a reference point $x$ and competitor $j$ put $S=|x_i|^2+|x_j|^2$ and $u=|x_i|^2/S$. The decision against $j$ is a cut at $p_i/(p_i+p_j)$ in $u$. If $y$ is within projective distance $d$, the two normalized projections on this pair are at projective distance at most $d/\sqrt S$. Indeed the unit vector in the pair orthogonal to the projected $y$ is orthogonal to $y$ itself, so its overlap with $x$ is at most $d$. Divide by $\sqrt S$. The difference of the two first-coordinate probabilities is bounded by this distance, by diagonalizing the difference of their rank-one projectors. If the projection of $y$ vanishes, $\sqrt S\le d$ and we conservatively count the entire range.

Under $\sigma$, $u$ is uniform independently of $S$, which has the beta $(2,m-2)$ law for $m>2$ and equals one for $m=2$. On either chosen side of the cut the boundary strip therefore costs at most $d\,\mathbb E[S^{-1/2}]$. Its width does not blow up for a tiny gain. Sum over $j\ne i$ to get $D_m d$.

**3. Combine.** Outside the union of the inside strips a strict winner of the smoothed point must win at the original point. If the original point wins, the smoothed point must either win or belong to an outside strip. These are two separate indicator tests of step 1, so each side incurs its error just once. Optimize with $d=[(m-1)r_m^k/(2D_m)]^{1/m}$ and cap the result at one. For two, three, four and eight modes the sufficient counts for .02 error are 81, 327, 774 and 4,924. These count preparation operations. They are unrelated to sweep duration $T$ or a detection clock.

## Disproof attempts and an instrument

* [Exact enumeration](stirtherace-exact.csv) uses unnormalized Gaussian-integer Jones matrices through six steps and separately propagates the polarization vector in three real dimensions. For the first-coordinate start and 70/30 target no ties occur in these words. A uniform permutation of that same initial state has perfectly even mean powers but first-label rate .50 in the binary case. This breaks the simpler mean-profile criterion.
* [Simulation](stirtherace-data.csv) uses seed 8623, 10,000 independent trajectories per start, with intermediate readings of the same trajectories. Candidates within $10^{-9}$ in score are bracketed and the first candidate reported separately. Algebra checks use $10^{-9}$. A simultaneous two-sided 99% Hoeffding allowance over three fields per row is .02488. The simulation alone lacks precision to establish .02 accuracy. [Controls](stirtherace-controls.csv) include direct categorical draws, a projection-distance check and finite-support separation. Run **python3 -B stirtherace.py** in a disposable copy.
* For an engineered test, start at $(1,0)$, use two independent equiprobable commands and measure both modal powers, reporting first when the normalized first power is below .70. Keep every launch. The finite model gives $28/36$ versus .70 for a fresh uniform residual or a direct categorical generator. In 4,000 independent launches reject the former for a rate at most .74, reject the latter for a rate above .74. With total independently bounded misclassification and command bias at most .004 each error is below .0002 by one-sided Hoeffding. Retain missing reads as adverse assignments. Check the power ruler and reset, and fit no thresholds to data. This tests how the residual was prepared. Conventional coherent optics with the same programmed commands and readout gives exactly the finite model result.

**Simplicity.** A direct categorical draw or an ideal quantum probability calculation is shorter if only the winner is requested. The mixing argument explains why the fixed-norm uniform ensemble is a possible equilibrium and predicts a transient cost. Every norm sphere is invariant separately, so this argument cannot choose the action scale. Check successive labels if the equilibrium wave is reused.
