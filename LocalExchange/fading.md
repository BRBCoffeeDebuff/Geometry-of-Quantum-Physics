# 60Q · Two radii and a disappearing fringe

[Index](README.md) · [Prior work and test design](fading-protocol.md) · [Program](fading.py) · [Data](fading-data.csv) · [Checks](fading-tests.csv) · [Replay](README.md#replay)

Suppose the source flips a fair coin between a crest and a trough. The usual once-per-turn wiggle vanishes. A twice-per-turn wiggle remains. A completely random phase washes both away. With the bright source in the [design](fading-protocol.md) this difference changes the probability of two clicks by up to 1.896 percentage points. In the weaker design it changes by only 0.0251 points.

![Comparing remaining negativity and the maximum deviation of the fringe from a flat line](fading.png)

The graph compares two quantities. Negativity measures a feature of a quantum state that is impossible for separable mixtures. It is dimensionless and can exceed one. The other quantity is the largest change in an actual probability. A small change in the latter can mask a much larger change in the former.

## Two radii on one disk

Keep the balanced [60P](paired.md) apparatus. On each trial take a phase $\Phi$ drawn from a fixed probability law independently of photon number and analyzer choices. Assume exact calibration for this theorem. Let $p(\theta)$ be joint silence averaged over the random source phase at analyzer setting $\theta$. For all nonzero harmonics it is equivalent to using joint clicks. With $d,c,g,z$ from 60P define

$$
q=\frac{g}{\sqrt{d(d+c)}},\qquad
r=\frac{\sqrt{d+c}-\sqrt d}{\sqrt{d+c}+\sqrt d},
\qquad C_k=\mathbb E e^{ik\Phi}.
$$

Sum two geometric series to obtain the Poisson kernel

$$
p(\theta)/q=\mathbb E\frac{1-r^2}{1-2r\cos(\theta+\Phi)+r^2}
=\sum_{k\in\mathbb Z}r^{|k|}C_k e^{ik\theta}.
$$

Thus the fringe measures the harmonic extension of the phase law at radius $r$. For positive brightness and efficiencies with $g>0$, an **exact full scan** determines every moment and hence the law by density of trigonometric polynomials. An unknown phase origin only rotates the recovered law. Lost access to either arm makes the fringe constant. An independent uniform analyzer error does the same. Even with known optics an unknown additional drift is convolved with the source drift.

After the unobservable common phases are averaged independently in both laboratories, the density matrix on matched labels $i,j$ of total $n$ has entries $(1-z)^2 z^n C_{i-j}$. Partial transposition exchanges the two B labels of each matrix entry. Distinct off-diagonal pairs then live in disjoint two-dimensional spaces with eigenvalues plus and minus the modulus of the entry. The diagonal stays positive. This is the [known correlated-state formula](fading-protocol.md). Thus the sum of negative eigenvalue magnitudes is

$$
\mathcal N=(1-z)^2\sum_{k\ge1}|C_k|\sum_{n\ge k}(n+1-k)z^n
=\sum_{k\ge1}z^k|C_k|
=\frac1q\sum_{k\ge1}(z/r)^k|\widehat p_k|,
$$

with $\widehat p_k$ the mean of $p(\theta)e^{-ik\theta}$ over a turn. The sums converge since $|C_k|\le1$. This measures the **twirled source before loss**, with all pair orders included. It is neither the amount of action deposited nor a count of usable entangled pairs. Uniform phase gives zero, fixed phase gives $\mu$. Among these laws only the uniform one gives zero.

## How unstable is the answer?

For positive efficiencies at most one, $c/d\le\mu$ since $d-(1+\mu)ab=1-ab+\mu[a(1-b)+b(1-a)]\ge0$. Thus

$$
0<r\le\frac{\sqrt{1+\mu}-1}{\sqrt{1+\mu}+1}<z=\frac{\mu}{1+\mu}.
$$

Even perfect counters incur exponential amplification. If two predicted fringes differ uniformly by at most $\epsilon$, then for every $K\ge0$

$$
|\mathcal N_1-\mathcal N_2|
\le \frac{\epsilon}{q}\sum_{k=1}^K(z/r)^k+\frac{z^{K+1}}{1-z}.
$$

Use the triangle inequality on the first $K$ magnitudes. Each remaining magnitude lies between zero and one. For $0<\epsilon/q<1$, choose $K=\lfloor\log(\epsilon/q)/\log r\rfloor$. The bound is at most
$[(z/r)/(z/r-1)+1/(1-z)]\,(\epsilon/q)^\beta$ with $\beta=\log z/\log r$.

**Sharp exponent.** Give $m$ equally spaced phases equal probability. Only multiples of $m$ survive. Against uniform phase, the exact maximum difference is $2qr^m/(1-r^m)$ and the negativity difference is $z^m/(1-z^m)$. A larger exponent would fail as $m$ grows. This concerns uniform functional error at fixed calibration. It gives no confidence band from a finite grid. For example a nonuniform density proportional to $1+\sin(M\Phi)$ is completely invisible at the $M$ equally spaced settings starting at zero, whatever the number of repetitions there.

## Checks and instrument

The [independent checks](fading-tests.csv) construct phase-averaged matrices, swap B indices and numerically diagonalize connected components through sectors 4, 9 and 18. The omitted negativity after sector $L-1$ is bounded by $(1-z)^2\sum_{n\ge L}n(n+1)z^n/2$. A separate direct angle average uses 10, 16, 64 and 128 settings. For orders 1 through 4 the alias bound is $q(r^{M-4}+r^{M+4})/(1-r^M)$. Errors pass these bounds plus $10^{-9}$ including the asymmetric held-out law. No sampling noise was added.

On one million fresh independent pumps of the bright design, set independent uniform continuous angles and average $\cos(2\theta)$ times the both-click indicator. Use fixed gates, keep all misses as in 60P and budget bias from missing records, phase setting, brightness drift, background and detector calibration together below 0.0008. Check the phase dial independently with a coherent probe and use blocked and attenuated runs. Uniform phase gives zero, the aligned binary flip gives 0.009237 and negativity $1/3$. Reject uniformity above 0.00462. For scores in $[-1,1]$ either directed error is below 0.0007 by Hoeffding conditional on calibration. This one real component misses a rotated signal. A second quadrature would need its own error allocation.

The disk picture simplifies the inverse problem under a strong common-phase model. Without it, positive and negative coherences in different photon sectors could cancel. That possibility needs its own bound.
