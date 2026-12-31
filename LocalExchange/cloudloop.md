# 70B · Two oscillators can hide the orientation of a triangle

[Index](README.md) · [Prior work and test design](cloudloop-protocol.md) · [Program](cloudloop.py) · [Data](cloudloop-data.csv) · [Cutoffs](cloudloop-cut.csv) · [Latitude](cloudloop-latitude.csv) · [Trials](cloudloop-trials.csv) · [Replay](README.md#replay)

**The same distances can hide different phases, even on an entire sphere.** Add an oscillator record to the light response. One device stores three real coordinates in three oscillators. The other stores two of those coordinates in the two quadratures of one oscillator, and the third coordinate in a second oscillator. Both have the same mean total excitation. They agree on the intensity comparison of **every pair** of directions.

Rotate a triangle of directions by half a turn. The second device's phase around it changes by **0.866 radians**. The first one's phase stays fixed. This defeats an extension of [70A](turnloops.md) to arbitrarily many amplitudes. Two oscillators already have infinitely many possible excitation levels.

![The extra phase reverses as the triangle turns. Truncating the two oscillators makes pair discrepancies tiny while the loop signal remains](cloudloop.png)

## The two records

Use the normalized spin-two reversal line $v(n)$ of [69Y](fivesky.md) and attach a canonical coherent state by a tensor product. For unit direction n put
$$
\alpha_R(n)=\sqrt\lambda(n_x,n_y,n_z),\qquad
\alpha_C(n)=\sqrt\lambda(n_x+i n_y,n_z),\qquad \lambda=1.5 .
$$
These are globally defined normalized ancillary states with a positive vacuum coefficient, so their lines are trivial and the product retains Chern number $-4$. The oscillator's mean total excitation is $\lambda$. The complex displacement has inner product
$$
\alpha_C(n)^\dagger\alpha_C(m)=\lambda[n\cdot m+i(n\times m)_z].
$$
For the real option the imaginary part vanishes. The [standard coherent overlap](cloudloop-protocol.md) is the exponential of that inner product minus $\lambda$. Both squared overlaps of complete responses are exactly
$$
\left(\frac{1+n\cdot m}{2}\right)^4 e^{-2\lambda(1-n\cdot m)} .
$$
This function has infinitely many spherical harmonics, consistent with an infinite projector span. Cyclic multiplication of the three complex overlaps adds the extra phase
$$
\lambda[(n_1\times n_2)+(n_2\times n_3)+(n_3\times n_1)]_z .
$$
This is twice the signed projected area times $\lambda$. No choice of individual phases can remove it. The oriented overlap phase on a latitude tends to $2\pi\lambda\sin^2\theta$ for the tag. Its total flux over the sphere vanishes, though the local phase changes.

Take three azimuths $0,120,240$ degrees with $\sin\theta=1/3$ in the north. All pair dot products are $5/6$. Rotate by $\pi$ about x. The base triangle phase is unchanged, while the extra phase goes from $+\sqrt3/4$ to $-\sqrt3/4$. The loop magnitude for either record is $(11/12)^6 e^{-3/4}=.28025139$. With the common spin phase removed its imaginary part is zero for real displacements and $\pm .11759554$ for the complex ones. This is an orientation effect in **state space**, with an apparatus that singles out an axis.

## Finite approximations

Keep oscillator occupations with total at most L and normalize. The discarded weight $\epsilon_L=\Pr\{\operatorname{Poisson}(\lambda)>L\}$ is direction independent. The full overlap is $(1-\epsilon_L)$ times the normalized retained overlap plus $\epsilon_L$ times the normalized discarded one by orthogonality. Thus the complex overlap error is at most $2\epsilon_L$, the squared overlap error at most $4\epsilon_L$ and its change under any common rotation at most $8\epsilon_L$. A three-edge product changes by at most $6\epsilon_L$ by telescoping. The truncated mean excitation is no larger than $\lambda$.

At $L=16$ there are at most $5(17)(18)/2=765$ coordinates. The worst pair intensity variation is below $5.40\times10^{-12}$ by the analytic bound, while the loop contrast persists. This disproves any dimension-independent implication from vanishing pair error to vanishing loop variation for general families, even with this mean occupation bound. It does not contradict the exact finite theorem. These families converge to a particular nonpolynomial pair law. Approaching a fixed low-degree law could be a stronger premise.

## Readout

In a programmable analogue with access to the complete states, prepare the three outputs independently and use a [controlled cyclic permutation](cloudloop-protocol.md) on the triple with a two-path reference. Measure in the quadrature perpendicular to the calculated base phase, fixing the sign by a known triangle. This gives a sign of mean equal to the rotated product's imaginary part in that convention. Randomize between the two orientations and flip the reported sign for the southern triangle. At .8 joint efficiency, unbiased independent replacement for misses yields mean zero for invariant loops and .09407643 for the example. This circuit would require coherent control of the tag, so a sealed intensity counter cannot implement it.

[Registered rule](cloudloop-protocol.md) — reject equal products for 6,270 or more positive signs in 12,000 independent triples. Calibrate both quadratures, orientation-dependent efficiency, reference phase and permutation errors against known product inputs. Bound total mean sign bias by .005 or withdraw the comparison. The binomial false rejection and miss risks are below .00000612 and .000000613. There is only one primary comparison.

[Simulation](cloudloop.py), seed 70002, includes direct tensor permutations for small cutoffs, independent oscillator coefficient sums, local phases, 1,600 random pairs, rotated triangles, latitude refinement and 50,000 batches. Bounds use the exact tail plus $10^{-9}$ numerical tolerance. The sampled discrepancy is a check, never the uniform guarantee.

**Decision.** Reject the idea that high precision on general pair distances or a small mean excitation makes phase inference safe. Conventional oscillator geometry accounts for the discrepancy. No extra physical direction, accelerated propagation or fundamental departure is required.
