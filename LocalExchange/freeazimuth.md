# 75J · Two views exclude every shortest meridian

[Index](README.md) · [Prior work and test design](freeazimuth-protocol.md) · [Program](freeazimuth.py) · [Data](freeazimuth-data.csv) · [Projections](freeazimuth-axes.csv) · [Calibration](freeazimuth-axeserror.csv) · [Trials](freeazimuth-trials.csv) · [Replay](README.md#replay)

Think of a sphere with one arm at the north pole and the other at the south pole. There are infinitely many shortest ways across. A wave could choose a different meridian on every launch, with any number of pauses. Can a detector tell that this entire explanation fails?

Yes. Take two samples at different times on separate launches. At the first, mix the arms with a relative analyzer angle of $-60^\circ$. At the second use $+60^\circ$. Average the sign in each sample and add the two answers. **The sum cannot exceed one** for any mixture of shortest arcs. A wave with a phase change between samples can score 1.126 even when every single fixed view of the two samples passes.

![A 60-degree turn in transverse phase and the failure of each fixed-axis test to see it](freeazimuth.png)

The left plot shows only the two interference components. Straight segments join the measured means as a visual aid. They do not show the wave's actual route on the sphere.

## What was removed

The real semicircle in [75I](onecrest.md) is no longer fixed across the ensemble. Start and end at orthogonal pure two-mode states, with the same preparation independent of the choice of interruption and readout. In a fixed mode basis write

$$
 |\psi\rangle=(\cos(\theta/2),e^{i\phi}\sin(\theta/2)),\qquad
 z=(\langle X\rangle,\langle Y\rangle)=\sin\theta\,(\cos\phi,\sin\phi).
$$

Here $X,Y$ are the Pauli interference observables. The metric on rays is half the unit-sphere metric in length. Its line element is $\sqrt{d\theta^2+\sin^2\theta\,d\phi^2}/2$. Length $\pi/2$ between the poles forces monotone $\theta$ and constant azimuth away from the poles, by equality in both arc-length inequalities. This also follows for any rectifiable path by arc-length parametrization. A meridian and its speed can be arbitrarily correlated. The same calculation applies to normalized complex classical amplitudes. On a balanced mixer the sign mean along a unit transverse direction $u$ is $u\cdot z$. The quantum calculation uses the corresponding projection probabilities.

For two times the transverse vectors on one shortest path are $r_1 e,r_2 e$ for a common unit $e$ and $0\le r_i\le1$. The maximum of $e\cdot(r_1 u_1+r_2 u_2)$ is bounded by the largest of $|u_1|,|u_2|,|u_1+u_2|$ by convexity on a square. All three norms equal one for our analyzers. The three nonzero corners are themselves shortest histories, reaching the equator on the first, second or both stops. This proves the advertised bound including arbitrary mixtures.

Take two means of magnitude $r=.65$ at azimuths $\pm30^\circ$ in time order. Their score is $\sqrt3\,r$. To produce them, turn to polar angle $\arcsin r$, change relative phase by $60^\circ$ at that latitude, then continue along the new meridian. The pole endpoints are unchanged. A switching analyzer must be calibrated independently. An unknown **common** offset preserves the ceiling. A relative error changes it according to the three norms above.

## All stops and the price of consistency

Here is an exact criterion for any finite list $z_1,\ldots,z_n$ of mean transverse vectors alone. Assign a planar vector $v_{ij}$ to each interval of stops $i\le k<j$ where $1\le i<j\le n+1$. Define

$$
 P(z)=\min\left\{\sum_{i<j}|v_{ij}|:\quad
 z_k=\sum_{i\le k<j} v_{ij}\right\}.
$$

**Shortest histories exist exactly when $P(z)\le1$.** Each meridian contributes a single direction times a nonnegative sine profile. Decompose the latter by height as in [75I](onecrest.md). Its mass is at most one. Averaging and combining vectors on each interval proves necessity. Conversely put probability $|v_{ij}|$ on a path that stays on the equator in that direction during just that interval, at the north pole before it and at the south pole afterward. Interpolate in the gaps and spend any unused probability on an arc completed between stops. Only transverse observations are guaranteed. Arm populations, extra stops or a speed limit could exclude these constructions.

For two stops this reduces to the classical geometric median problem
$$
 P=\min_v |v|+|z_1-v|+|z_2-v|.
$$
In the example the three points form an equilateral triangle. By symmetry and convexity the center minimizes the sum, giving $\sqrt3 r$. Every single direction projected onto a real line instead needs only the range of the three projected coordinates, at most $r$. The equilateral example at $r=1/\sqrt3$ is realized by the three equally probable meridians with angles $-60^\circ,0,+60^\circ$ for the first-only, both and second-only intervals.

## How good is a length check?

Append zero vectors $z_0=z_{n+1}=0$, and put $d_i=z_i-z_{i-1}$ and $V=\sum_i|d_i|$. Then

$$
 \frac{V}{2}\le P(z)\le\frac{V}{\sqrt3}.
$$

Each interval contributes at most twice its weight to $V$. For the other direction the standard finite-dimensional [transport dual](freeazimuth-protocol.md) is the maximum of $\sum_i p_i\cdot d_i$ subject to $|p_i-p_j|\le1$. Indeed the convex unit ball is the hull of normalized interval pulses. In increment coordinates each pulse has opposite unit vectors at its endpoints. Taking the polar gives the constraints and finite-dimensional separation gives equality. The minimum and maximum are attained, fixing an arbitrary common translation of the $p_i$.

By the planar Jung bound, a set of diameter one fits in a circle of radius $1/\sqrt3$. For completeness a smallest enclosing circle is supported by a diameter or by three boundary points surrounding its center. In the second case some consecutive central angle is between $120^\circ$ and $180^\circ$, so its chord has length at least $\sqrt3$ times the radius. Translate that center to zero, using $\sum d_i=0$, and apply Cauchy–Schwarz termwise. A single pulse and the equilateral example respectively attain the constants. In the example $V=1.95$, which passes the test $V\le2$. The earlier three-stop mean still fails even with arbitrary meridians since its projected variation is $92/39>2$.

## Numerical and instrument tests

The linked program exponentiates rotations and a phase plate directly. A separate linear program uses all intervals and a polygon of $m$ directions. Its upper estimate $P_m$ is feasible. Its dual vectors divided by the largest interval norm, or by one if larger, give a lower estimate of at least $P_m\cos(\pi/m)$ by angular coverage. The zero input initially exposed division by zero in dual normalization. The corrected denominator is at least one. With 256 directions the example lies between 1.125776 and 1.125862, agreeing with 1.125833. Tests include random mixtures, irregular complex lists through eight stops, opposed vectors, a common phase offset and unequal axis errors. These are deterministic calculations apart from the seeded examples.

The only registered sampling test uses 8,192 independent launches at each selected analyzer. Assign settings independently of state preparation. Calibrate phases, loss, endpoints and stop error to a total .003 probability bias per analyzer. Keep all flags and times, counting a miss as zero successes before converting to signs. Reject the shortest model when the sum of sample signs averaged separately exceeds
$$
 1+.012+\sqrt{4\log(1000)/8192}=1.07008
$$
approximately. This has one-sided sampling error at most .001. In 20,000 simulated repetitions per case, seed 75010, the adverse boundary never rejected and the adverse phase change rejected 19,994 times. If the true axis separation is smaller by .1 radian the null ceiling can itself rise to 1.0853. A failure under bad calibration has no geometric force.

**Assessment.** The geometry rules out a whole class of histories using two ordinary settings. It gives no new optical prediction beyond superposition and the postulated length minimum. The next task is to replace exact shortest travel by a bound on how much farther a wave must move.
