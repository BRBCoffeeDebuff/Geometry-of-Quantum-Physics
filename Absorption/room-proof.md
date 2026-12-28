# 30J · A bound on accepted output multiplicity

[Reader version](room.md) · [Literature and frozen comparison](room-protocol.md) · [Finite clock construction](comb-proof.md)

## Statement

Keep [30H](chirp-proof.md) and [30I](comb-proof.md). Prepare one early or late pulse with equal probabilities and relative time $\tau$. In units $B=2\pi\hbar/\tau$ the signal energy is $6+y$, with $f(y)=\cos^2(\pi y/2)$ on $[-1,1]$ and zero elsewhere. The additional quadratic phase coefficient $\beta$ is a sum of two independent uniforms on $[-D/2,D/2]$, $D>0$. A reference is prepared independently on an energy interval of length $W=.75$. Translate its energy origin to zero. Include all reference and detector degrees of freedom in a closed, conserving unitary. Accepted outcomes are stationary orthogonal sectors within each total. A correct sign contributes +1, a wrong one −1, anything else zero. Both valid reports require signal vacuum, specified exclusive gain $5B$ and the corresponding residual energy.

At total $6+x$ let $K(x)$ be the **sum** of the dimensions of the two accepted output spaces. For an actual closed device include every inaccessible register, material state and environment associated with a successful record. The bound also applies to any apparatus whose difference of accepting effects on the input has rank at most $K(x)$. The latter condition may hold even if the physical output is larger.

For mean signed score $\bar S$,

$$
|\bar S|^2\le \frac{2\pi^2}{3D}\int_{-1}^{1+W} K(x)\,dx.
$$

In particular if there are at most k directions per label per total,

$$
|\bar S| \le \min\left(1,\sqrt{\frac{4\pi^2(2+W)k}{3D}}\right).
$$

This holds for every initial energy law, including continuous and singular laws. A guarantee throughout the coefficient interval implies the same lower requirement on k as a guarantee for the triangular average. In conjunction with 30I the **least sufficient uniform cap** on accepted directions per label grows as $\Theta(D)$ for a fixed positive signed advantage below .11025885, also if a fixed positive upper bound on mistakes is required. This statement concerns the order of growth. The gap between the constants is large.

## Proof

Start with a pure reference of energy law R. At each occupied energy a single normalized direction represents its incident component, even when the energy has degeneracy. As in [30H](chirp-proof.md#relative-time-labels-and-a-nuisance-parameter) the incident vectors at a fixed total in $L^2(R)$ are

$$
v_{j,\beta,x}(a)=\sqrt{f(x-a)}e^{-2\pi i j(x-a)}e^{i\beta(x-a)^2},\qquad j=0,1.
$$

The integration measure is $dx\,dR(a)$. For the difference $\Delta_x$ of the two phase-averaged outer products, and $d=|a-b|$, the kernel magnitude is

$$
|\Delta_x(a,b)| =
2\sqrt{f(x-a)f(x-b)}|\sin(\pi d)|
\,\operatorname{sinc}^2\!\left(\frac{D}{2}d(2x-a-b)\right),
\qquad\operatorname{sinc}(t)=\frac{\sin t}{t}.
$$

This follows by averaging each of the two uniform phases. For $a=b$ the kernel vanishes exactly, including any atoms of the reference. For $d>0$ integrate its square over x. Use $f\le1$ and $\int_{\mathbb R}\operatorname{sinc}^4 t\,dt=2\pi/3$. The latter follows by Parseval from the convolution of two uniform densities on $[-1,1]$, whose squared integral is $1/3$. Hence

$$
\int_{\mathbb R}|\Delta_x(a,b)|^2dx
\le \frac{8\pi}{3D}\frac{\sin^2(\pi d)}d
\le \frac{8\pi^2}{3D}.
$$

Use $|\sin(\pi d)|\le\min(1,\pi d)$. This cancellation matters near zero separation. Estimating each state's purity separately could retain a nondecaying diagonal for atomic clocks. No inverse derivative of $y^2$ is taken at its stationary point. Integrating against $dR(a)dR(b)$ gives the same bound on $\int\|\Delta_x\|_{\rm HS}^2dx$, where the squared Hilbert–Schmidt norm is the squared kernel integral. Tonelli applies to this nonnegative quantity.

Let $A_x$ be the signed difference of the two accepting effects. Equivalently pull back the difference of the two output projections through the conserving isometry at x. Compression cannot increase rank or operator norm. Thus $\|A_x\|_{\rm HS}^2\le K(x)$ and $\|A_x\|\le1$. The two equal priors give

$$
|\bar S|=\frac12\left|\int\operatorname{Tr}(A_x\Delta_x)dx\right|
\le \frac12\left(\int K(x)\,dx\right)^{1/2}
\left(\int\|\Delta_x\|_{\rm HS}^2 dx\right)^{1/2}.
$$

Use Cauchy–Schwarz twice, first on matrices and then on the finite interval of possible totals. Infinite rank on a set of positive length makes this bound vacuous. For a mixed reference, decompose the initial physical state into pure states on the same energy interval. The inequality is uniform in the preparation and each signed score enters linearly. This avoids enlarging the physical output by a purifying register.

For sufficiency choose the [30I device](comb-proof.md#a-sufficient-construction) with n proportional to D and enough blank channels. At a given total there are at most $\lfloor n/2\rfloor$ disjoint pairs. One accepted vector per pair per label suffices. Its bound holds uniformly over $\beta$. The clock can have a continuous **output** spectrum even for discrete input. A finite number of initially occupied clock energies and a finite number of accepted output directions are logically distinct constraints. They need not be multiplied to obtain a size for the device.

## Best mean score for a fixed clock

For finite sites, use the two phase-averaged matrices with the square roots of the clock populations included in the incident vectors. Apply the [Ky Fan principle](room-protocol.md) to the two effects of rank at most k. Take the k largest positive eigenvalues and the k most negative eigenvalues of $\Delta_x$, omitting absent directions. Half the sum of their absolute values is attainable since the two spectral subspaces are orthogonal. They can be mapped isometrically to the accepted spaces, leaving all other directions blank. The matrix is unitarily equivalent to an imaginary antisymmetric matrix. Indeed $1-e^{-2\pi i(y-y')}=2i e^{-\pi i(y-y')}\sin(\pi(y-y'))$ and the remaining factor is real symmetric. Thus eigenvalues pair in opposite signs. The code sums the first k positive ones. Ties admit any orthonormal completion within the tied space.

With known phase, undo it and the difference of two pure outer products has rank at most two. One direction per sign suffices. This also explains why the limited reader succeeds when D vanishes. Erasing coherence between distinct clock energies instead makes the two matrices identical. With a continuous residual spectrum that is simple at each energy, one exclusive meter state per label and no other accepted degrees of freedom, k is one. Allowing a dissipative bath but ignoring its state when counting k is invalid.

## Reproduction and diagnostics

Run [room.py](room.py) and [room_plot.py](room_plot.py) as in [the replay instructions](README.md#replay). [75 score rows](room-data.csv) use equally weighted midpoints of the interval, equally weighted sites including its edges, or unequal sites $a=Wu^{1.4}$ and weights proportional to $1+.6\cos(2\pi a/W)$ with u the grid midpoint fraction. Counts one, four, seven, eight and sixteen change the apparatus. The uniform midpoint series also samples the continuous clock. It is not a convergence certificate for every reference law.

For each fixed input the code refines 16-point Gauss integration over successively doubled partitions in x, also splitting at physical band edges. Successive changes are under $1.9\times10^{-7}$, including the withheld seven-site and D = 91 settings. This is an empirical error check. The upper bound uses no quadrature. The [independent checks](room-check.csv) instead propagate the two columns through the chosen rotation at four totals, averaging the squared output amplitudes over the triangular distribution using 160 nodes per half. The averaged matrix residual is below $10^{-13}$. These rows are **densities per unit x**, not per-launch probabilities. They include the swapped, fully dephased and informed controls. Integrated scores are bounded in magnitude by one.

The [range comparison](room-scale.csv) uses the conservative guarantee and exact strip formula from 30I for larger clocks. It does not simulate a full 32,768 by 32,768 unitary. The pointwise lower bound uses only the proved continuum integral enclosure, site count and phase range.

## Test calculation

At D = 8,192, k = 1 the universal bound is .06646464 rounded up. With n = 32,768 the 30I construction guarantees at least .10997578. Call the exact bound plus .003 p and the conservative lower guarantee minus .003 q. For $N=65536$ independent launches, reject at a signed sum of at least $m=5800$. Hoeffding gives size at most $\exp(-(m-Np)^2/(2N))<.000007$ and miss probability at most $\exp(-(Nq-m+1)^2/(2N))<.000014$. These bounds are conditional on the mean bias allowance. [The trial table](room-cost.csv) also illustrates two artificial score distributions on the endpoints of the score range using seed 3001001. Simulated zero rejections or zero misses in 50,000 replicates give no exact guarantee. This is the sole planned rejection rule. Other calculations diagnose the model.
