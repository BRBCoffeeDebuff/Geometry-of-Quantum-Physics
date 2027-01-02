# 91X · How long to listen and what to keep

[Index](README.md) · [Prior work and test design](onememory-protocol.md) · [Program](onememory.py) · [Data](onememory-data.csv) · [Complex pairs](onememory-pairs.csv) · [Grid](onememory-grid.csv) · [Power](onememory-power.csv) · [Replay](README.md#replay)

**Try to tell two signals apart when they differ only at the end.** Give the meter eight identical early pieces, each carrying probability $1/16$, then a last piece with probability $1/2$ and either sign. A single excitation spans the pieces. The two complete waves are orthogonal. The target load is one for plus, zero for minus, with equal chances. At each early date score squared error with weight $1/8$, and at the end with weight $9/32$. The load can only increase. Vacuum must leave it untouched.

Read out the first four pieces. An early hit earns the best blind guess, half a unit. On silence, collect the next four pieces into **one optical mode** and mix that mode with the last piece. The resulting two amounts are about .9714 and .0286. Every launch pays once in this ideal example. The payment size varies even though the source always sent one excitation.

| Strategy | Early detection probability | Weighted error |
|---|---:|---:|
| Wait for the last sign | 0 | .50000000 |
| Use every early arrival | .50 | .50000000 |
| Tap half of each early arrival | .25 | .48828125 |
| Use the first four | .25 | **.47265625** |
| Use the first four, then erase the stored phase | .25 | .51953125 |

The half tap and the first four have the same distribution of final amounts. Their difference, exactly $1/64$ in score, comes from *when* the early load is credited.

![The earliest four and a uniform half tap end at the same early mass. The best mass changes with the cost of the final error.](onememory.png)

## Two waves at any finite number of dates

Use [91W's assumptions](payonce.md), with no label requirement. Let $H,L$ be normalized pure single-excitation inputs, possibly nonorthogonal, and write $G_k$ for the Gram matrix of their restrictions through date $k$, including all modes delivered by then. Use dates $1,\ldots,m$, positive weights $w_k$, and $W_j=\sum_{k=j}^m w_k$. All quantities are dimensionless. For a matrix
$$
 E_j=\begin{pmatrix}x_j&t_j\\\bar t_j&y_j\end{pmatrix},\qquad
 b(E_j)=\frac{|t_j|^2}{x_j+y_j}
$$
put $b(0)=0$. The exact minimum over quantum instruments is
$$
 \boxed{\displaystyle 2J_{\min}=\min\sum_{j=1}^m\big[(W_1-W_j)x_j+W_j b(E_j)\big]}
$$
where
$$
 E_j\succeq0,\qquad M_k=G_k-\sum_{j\le k}E_j\succeq0,\qquad M_m=0.
$$
This is a compact convex optimization. At zero trace continuity follows from $|t|^2\le xy$. The minimum exists.

**Necessity.** Reduce to at most one payment by [91W](payonce.md). Group by date of first positive payment, assigning all remaining histories to the last group, including zero. Pull each date event back to a positive measurement effect on the full input and take its matrix elements between the two waves to define $E_j$. The cumulative event through any earlier date $k$ acts only on the prefix and annihilates prefix vacuum. Its effect is bounded by the identity there, giving $M_k\succeq0$ even on arbitrary superpositions of the two signals. Completeness gives the last equality. Prior to group $j$ the high loss is its entire high probability $x_j$. After that the binary posterior bound in [91S](firstamount.md) gives at least $b(E_j)$ before the prior factor. For example, refine by final transcript, sum $\alpha\beta/(\alpha+\beta)$ for the two label probabilities, and apply Cauchy–Schwarz and $|t_j|\le\sum\sqrt{\alpha\beta}$. The same proof works for densities.

**Sufficiency.** Append the new modes to a retained pair with Gram $M_{k-1}$, taking $M_0=G_0=0$. The available pair has Gram $E_k+M_k$. Map it isometrically to output ports of Gram $E_k$ and retained modes of Gram $M_k$. Equality of Grams makes this well defined on their span. Complete to a unitary with empty ports. In the extracted ports diagonalize the difference of the two unnormalized projectors and post the high posterior on detection. This attains $b(E_k)$ by the same binary result. A zero posterior can stay silent. On no detection preserve coherence with the incoming wave. Single-excitation linear optics implements the required mode maps in this idealization. A controller and external supply are still needed to realize the posted amounts.

**One stored mode suffices.** Suppose some optimum has $M_k$ positive definite for $k<m$. Some later extraction must have $x_j>0$ since the remaining high mass is at least $(M_k)_{HH}$. Before the first such $j$, move any intervening low-only matrices to the final date. This relaxes the prefix constraints, leaves their zero high cost unchanged, and can only decrease the last $b$ by increasing its denominator. If that improved the score we already have a contradiction. Otherwise every residual between $k$ and $j-1$ now dominates $M_k$. Move a sufficiently small fraction $\epsilon$ of the current $E_j$ to $k$. This is feasible. By subadditivity and homogeneity of $b$, twice the error falls by at least
$$
 \epsilon(W_k-W_j)\,[x_j-b(E_j)]
 \ \ge\ \epsilon(W_k-W_j)\frac{x_j^2}{x_j+y_j}>0 .
$$
Contradiction. Thus every optimal matrix schedule has $\operatorname{rank}M_k\le1$. The construction needs at most one retained mode **between** dates, plus its vacuum sector, fresh ports, gates, classical control and a phase reference. This does not bound the physical size or coherence time of the apparatus. With only separate number measurements in each slot, both signs in the example have the same data law. Allowing a coherent reference or a different instrument changes that comparison.

## A closed solution when the beginning is identical

Let there be $n=m-1$ early dates, total early weight one, early cumulative probability $P_i$ with $P_n=1/2$, and terminal weight $\lambda$. Before the last sign, the Gram is $P_i$ times the all-ones matrix. Every early extraction must therefore be a multiple of that matrix. Write $X_i$ for cumulative extracted probability and $X=X_n$. The early risk is $1/2-X_i/4$ because the meter posts .5 when triggered and zero otherwise. The final risk is
$$
 \frac X4+\frac{X^2}{4(1-X)}=\frac{X}{4(1-X)} .
$$
The remaining two waves have mass $1-X$ each and inner product $-X$. A balanced mixer compares amplitudes $\sqrt{1/2-X}$ and $\pm\sqrt{1/2}$. The two terminal posteriors are $(1\pm\sqrt{1-[X/(1-X)]^2})/2$. Their unconditional probabilities are $(1-X)/2$ each. These probabilities include both labels with their priors.

For fixed $X$ take $X_i=\min(P_i,X)$, the earliest feasible schedule. Minimize
$$
 J(X)=\tfrac12-\tfrac14\sum_i w_i\min(P_i,X)+\frac{\lambda X}{4(1-X)},\qquad 0\le X\le\tfrac12 .
$$
Between corners its derivative is $[\lambda/(1-X)^2-\sum_{P_i>X}w_i]/4$. Check corners and the stationary points. For equal increments and equal weights in the continuum, the sum becomes $X-X^2$. The solution satisfies $\lambda=(1-2X)(1-X)^2$ for $0<\lambda<1$. Wait for $\lambda\ge1$. At zero terminal weight taking all early mass suffices. The main example has $X=1/4$ on both grids. The continuum score is .4765625. The difference from the eight-date score is quadrature, not sampling error.

## Numerical and experimental checks

Run **python3 -B LocalExchange/onememory.py** in the [pinned environment](README.md#replay), seed 91024. [96 cases](onememory-data.csv) check the corner solution against an independent constrained search over every tap and direct two-mode propagation with complex phases. The errors are below $10^{-7}$ for the search and $10^{-8}$ for the optical identities. [Grid refinement](onememory-grid.csv) gives .47653198 at 1024 early dates. [160 general complex pairs](onememory-pairs.csv) test optical probabilities against the matrix cost and a feasible advance from a full-rank store. They do not prove global optimality. The proof above does that. The column named measured is simulated.

For the [registered comparison](onememory-protocol.md) compare the half tap and the first four. Require the half-tap mean minus the first-four mean to exceed $2[.001+(1+9/32)\sqrt{\log(400)/400000}]=.01191746$ at 200000 independent launches per arm. This is one directional .005 test. Missing half-tap records cost zero, missing first-four records cost $1+9/32$. Physical silence retains its actual score. Calibrate the switching times, source, tap probabilities, relative phase, efficiency, meter and storage loss before assigning the .001 budget. Keep blank, double and recovery flags. [12000 simulations per loss rate](onememory-power.csv) give power .9953 without lost logs and .0268 with .5% lost. Failure of that comparison would bear on the programmed receiver and error budget. A noiseless classical observer with exact complex field access could post .5 at the first early date and wait for the sign before correcting upwards. That observer has different resources.

**Decision.** A pair of waveforms can be reduced to a one-mode memory for this task. Conventional quantum mechanics gives the same proof. A timing tradeoff and a count of retained modes still leave the physical origin of the payment open.
