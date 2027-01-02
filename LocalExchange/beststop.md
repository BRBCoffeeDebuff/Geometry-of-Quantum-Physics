# 86L · The best stop and splitter for one mean reading

[Index](README.md) · [Prior work and test design](beststop-protocol.md) · [Program](beststop.py) · [Data](beststop-data.csv) · [Other occupations](beststop-trials.csv) · [Optimum](beststop-check.csv) · [Replay](README.md#replay)

Stop a little before halfway. Mix the incident mode and the receiving mode, admitting 12.35% of source power and 87.65% of pad power into one output. Measure that output's mean as a fraction of the incident mean. A single excitation can give **77.57%**. Vacuum and multiple occupations alone reach at most **63.19%**.

The gap is **14.38 percentage points**. No other stop or linear mean-power reading normalized between zero and one gives a larger difference between these two ceilings under [86I's speed constraint](fringecost.md). The [simpler halfway choice](midfront.md) already gets 13.91 points. A small reading is ambiguous because both families can produce it.

![The optimal stopping fraction and comparison of source transmissions at that time](beststop.png)

This is a statement about an ideal measurement contrast. The same setting need not minimize sample size in the presence of a particular noise source. Multiple photons passing independently through a passive network evade the required many-body rate limit. The bound assumes that limit is established by other means.

## Exact optimum

Measure time in units of inverse occupied angular half bandwidth. For a one-particle effect $0\le E\le I$ read the expectation of $\sum_i E_i/n$ in each nonempty number sector, weighting sectors by their share of the incident mean. This includes any fixed passive mixer and a chosen output or groups of outputs. Let the two maxima be $S(E,t)$ with one excitation, and $M(E,t)$ for preparations with only multiple occupations and optional vacuum. Optimize each over all allowed fixed devices. Then

$$
\max_{E,t}\ [S(E,t)-M(E,t)]=G=\sqrt{\frac{13-5\sqrt5}{88}}.
$$

Write $\varphi=(1+\sqrt5)/2$, $K=\varphi/\sqrt2$. An optimal time is $t_*=\arctan(1/K)=0.718281516\ldots$, giving $2t_*/\pi=0.4572722\ldots$ of the earliest unrestricted complete transfer. The appearance of $\varphi$ is algebraic and specific to this optimization.

### An upper bound on every linear measurement

For $0\le t\le\pi/2$ a one-particle density matrix has source population at least $\cos^2 t$. A linear maximum under this restriction can be taken pure. Indeed in finite dimension a matrix of rank at least two admits a nonzero Hermitian perturbation on its range preserving trace and source population. Small perturbations of both signs remain positive. Alternatively the state decomposes into pure states with the same source population by successive rank reductions. For countably many modes one may truncate onto the source and finitely many other basis states, putting lost trace back on the source, and take the trace-norm limit.

A pure maximizing direction has the form $(c,s)=(\cos\theta,\sin\theta)$ in the plane of the source and one orthogonal combination, with $\theta\le t$. Absorb phase into the second basis vector. It is attainable by rotating through $\theta$ in time $t$. As a competing pair take the symmetric state

$$
(c,sx,sy),\qquad x^2+y^2=1,\quad y/x=K\tan\theta,\quad x,y\ge0 .
$$

The basis is both in the source, one in each, both in the second mode. This state is accessible at the same speed by rotating the first configuration toward the combination $(x,y)$ of the others. Later than $\pi/2$ both families can already attain the largest eigenvalue of any effect by rotating directly to a single mode or to a pair in it. At time zero both coincide.

The one-body density matrices of the pure single and this pair have a traceless difference with positive eigenvalue

$$
D=\sqrt{(s^2 x^2/2)^2+
\left[cs-sx(c+sy)/\sqrt2\right]^2}.
$$

This is the largest advantage any effect can give the single over **this** pair, by projecting onto the positive eigenspace. Thus $S-M\le D$. We only need a good competing pair at each angle. Keeping $x=y$ fixed for all angles fails to supply a useful uniform bound. The numerical table records that attempt.

**Check $D\le G$ by a polynomial identity.** Put $h=\sqrt2 x$, $U=h^2(1-h^2/2)/2$, $Q=1+(\varphi-1)h^2/4$. Substitution gives

$$
D^2 Q^2=U^2/4+(U/2)(\varphi-1-\varphi h/2+h^2/2)^2.
$$

Write $h=3w/[2(1+w)]$, which covers the required interval from zero to $\sqrt2$ with finite $w\ge0$. The polynomial
$4\cdot704\cdot64(1+w)^8 Q^2(G^2-D^2)$ is $(w-2)^2$ times a polynomial with positive coefficients. In increasing order the coefficients are $A+B\sqrt5$ with these integer pairs.

| Degree | A | B |
|---|---:|---:|
| 0 | 6656 | −2560 |
| 1 | 59904 | −23040 |
| 2 | 195648 | −76224 |
| 3 | 297664 | −106688 |
| 4 | 211176 | −51156 |
| 5 | 52368 | 2004 |
| 6 | 4475 | 2216 |

Each is positive by squaring when $B<0$. Both sides have degree at most eight. The program verifies the identity at nine distinct integer arguments with exact rational pairs representing numbers in $\mathbb Q(\sqrt5)$. Equality occurs at $h=1$, i.e. $x=y=1/\sqrt2$ and $\theta=t_*$.

### A device and measurement that attain the bound

Use both rotations above at this equality angle. Let $c=\cos t_*$, $s=\sin t_*$. The positive eigenspace measurement is

$$
E=\begin{pmatrix}a&g\\g&1-a\end{pmatrix},\qquad
a=\tfrac12(1-s^2/(4G)),\qquad
g=\sqrt{a(1-a)} .
$$

Its eigenvalues are 0 and 1. The source transmission $a=0.1235311\ldots$ is the fraction measured if only the source mode is illuminated. The gap to the proposed pair is $G$. To prove optimality we must rule out a better multiple input at this setting.

Reduce any multiple sector to two particles. Their source-pair population is at least $c^2$ by survival. On their symmetric two-mode space the averaged effect has diagonal $(a,1/2,1-a)$ and adjacent off-diagonal entries $g/\sqrt2$. Add $\lambda$ to the first entry, where

$$
\mu=1-a+g/\sqrt2,\qquad\lambda=\mu-a-g/K>0.
$$

Use $Kg=1/2-a$ to check that $(c,s/\sqrt2,s/\sqrt2)$ is a strictly positive eigenvector with eigenvalue $\mu$. This is the largest by positivity. Sectors with an unmeasured spectator have effect at most $1/2$ and no added term. Subtracting the penalty gives the upper bound $\mu-\lambda c^2$ for every multiple sector, attained by the named pair. Thus no larger occupation improves it and the upper and lower proofs agree.

## Verification and use

An independent search minimizes the largest eigenvalue of the penalized observable minus the known population times its penalty. It then varies splitter and time using no algebraic optimizer as input. The fitted gap matches the proof within $10^{-8}$. Direct exponentiation verifies both rotations. Additional checks include occupations 3, 9 and 26, a balanced port, two other stops and the late limit. The [prior screen](beststop-protocol.md) uses only the general trace-distance formulation of Sacchi §II. That paper's addendum notes corrections to results in §III, which are unnecessary here.

For a fresh prospective test, set this stop and splitter independently before measurement. With calibrated mean input one, second moment at most two, upward systematic allowance 0.005 and ideal number readings, a mean of at least 0.69 over 100,000 independent launches rejects the multiple-only hypothesis with less than 1% error by Chebyshev. Include all launches. Verify transmissions and phase on known reference inputs and budget time and linearity errors. The earlier proposed settings are alternatives, so simultaneous testing would require a multiple-test correction. For a corrected lower limit $A$ the inferred single share is at least $(A-0.63190450)/0.14379832$ when positive, subject to the overall single ceiling.

The underlying obstacle remains the full generator calibration. Geometry improves the readout conditional on the occupation model. The test does not obtain a number ladder or the action scale from phase motion.
