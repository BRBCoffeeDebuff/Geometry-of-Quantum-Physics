# 38N · The best possible fit to a fixed detector level

[First read the example](level.md) · [Prior work](level-protocol.md) · [Finite test](level-test.md) · [Numerical checks](level-check.md)

## Statement and domain

Use the single, normalized, real matched mode of [38K](meter-proof.md), $X=a+a^\dagger$ with vacuum law $\gamma=N(0,1)$. Units of quadrature and pointer displacement are dimensionless. Prepare a separate detector in a pure state $e$ and apply $\exp(-iX\otimes P)$, defined by the joint spectral calculus for a fixed self-adjoint $P$. Any constant control after this can be undone in the choice of coordinates provided the zero-input ray still means ready. Include every coupled auxiliary state in this description.

A blank tests $B_0=|e\rangle\langle e|$. Write $Q=I-B_0$ for signal. Assume the exact calibration
$$
\psi_x=e^{-ixP}e,\qquad b(x)=|\langle e,\psi_x\rangle|^2=e^{-x^2/2}.
$$
It also follows if the blank rate on every coherent shift of mean $m$ is $e^{-m^2/4}/\sqrt2$. That rate is the convolution of $b$ with $\gamma$. The Gaussian transform is nowhere zero, so the convolution is injective on bounded functions as distributions (divide on compactly supported Fourier tests). Continuity gives the pointwise law. A finite set of calibration data cannot justify this inference exactly.

Consider a stored action observable for which $e$ has value zero and $E\le Q$ is the spectral projector at a specified positive step $c$, of dimension $d$. Read it at the turn before feedback, erasure or preparation of another system. These two tests commute. The coupling generator $P$ need not be the storage observable. Tracing out the vacuum field gives
$$
\rho=\int |\psi_x\rangle\langle\psi_x|\,d\gamma(x),\qquad
B=\operatorname{Tr}(B_0\rho)=1/\sqrt2,\qquad S=1-B .
$$
This mixture follows by the spectral projections of $X$ even for an entangled output. The joint probability of signal and storage at $c$ is $\operatorname{Tr}(E\rho)$. Define $L(E)=S-\operatorname{Tr}(E\rho)$ and $L_d=\min_E L(E)$. Conditional leakage is $L_d/S$.

**Theorem.** With $r=2-\sqrt3$, for every finite $d\ge1$,
$$
r^{d+1}\le L_d\le r^d,\qquad L_1=S-(1-r)r.
$$
Optimization permits arbitrary orientation of the level. Additional constraints on its implementation can only lower the success probability.

## The orbit is fixed

By the spectral theorem $k(x)=\langle e,\exp(-ixP)e\rangle$ is a characteristic function up to sign. The difference of two independent draws from this spectral measure has characteristic function $|k(x)|^2$ and is standard normal. The [Lévy–Cramér theorem](level-protocol.md) gives a Gaussian law for $P$ in $e$ with variance $1/2$. The mean is free. Removing it changes each vector by a scalar phase and leaves the detector mixture unchanged. A shift of generator can affect the outgoing field and the work.

On the resulting orbit
$$
K(x,y)=\langle\psi_x,\psi_y\rangle=\exp(-(x-y)^2/4).
$$
This also follows from [33Q](../ActionScale/rigid-proof.md) on a real line. The ordinary coherent states $|x/\sqrt2\rangle$ have precisely this Gram matrix. Sending each orbit vector to that coherent state preserves all norms of finite linear combinations, hence extends to a unitary on their closed spans. The real coherent line is total by uniqueness of the entire power series of overlaps in the number basis. A spectator complement contributes zero weight. An exact Gaussian calibration rules out a finite-dimensional or semibounded **generator** since its spectral measure would lack full real support. A positive stored action is allowed.

## Spectrum before and after the blank test

In this representation the pointer coordinates have vacuum variances $1/2$ each and the position mean moves by $x$. The centered Gaussian mixture has covariance $\operatorname{diag}(3/2,1/2)$. A unitary squeeze scaling position by $3^{-1/4}$ and momentum by $3^{1/4}$ makes this $(\sqrt3/2)I$. The latter is equivalently a circular complex Gaussian mixture of coherent states with mean occupation $h=(\sqrt3-1)/2$, by equality of Weyl characteristic functions. Angular averaging kills off-diagonal terms. The squared radius $v$ has exponential density of mean $h$, so
$$
\lambda_n=\int_0^\infty e^{-v}\frac{v^n}{n!}e^{-v/h}\frac{dv}{h}
=(1-r)r^n,\qquad r=\frac h{1+h},\quad n=0,1,\ldots .
$$
The inverse squeeze preserves parity. The ready vector is the original oscillator ground state and is generally **not** the top eigenvector of $\rho$.

Let $\mu_j$, $j\ge1$, be the descending positive eigenvalues of $C=Q\rho Q$ on $e^\perp$. The synthesis operator $Tf=\int Q\psi_x f(x)d\gamma(x)$ satisfies $TT^\dagger=C$. Its other product has kernel
$$
K(x,y)-e^{-(x^2+y^2)/4}.
$$
This is the [known characteristic-function covariance](level-protocol.md) with the mean function subtracted and no fitted parameters. The nonzero spectra agree. All operators used for the trace bounds are positive trace class.

The max-min principle gives $\lambda_{j-1}\ge\mu_j\ge\lambda_j$. The upper bound restricts candidate $j$-planes to $e^\perp$. For the lower bound the top $j+1$ directions before compression contain at least a $j$-plane perpendicular to $e$. Ky Fan's principle gives $\max_E\operatorname{Tr}(E\rho)=\sum_{j=1}^d\mu_j$, attained by taking the top compressed directions. Summing the two geometric tails for $j>d$ proves the bounds.

All odd eigenvectors survive compression unchanged. Their total weight is $r/(1+r)$. The compressed even block has trace $S-r/(1+r)=0.08156835\ldots$, below $\lambda_1=0.19615242\ldots$. Hence $\mu_1=\lambda_1$, with optimizer the squeezed first excited vector. Explicitly for the pointer annihilator $a_p$, the widened ground state is annihilated by $(a_p-r a_p^\dagger)/\sqrt{1-r^2}$. Its first excitation has only odd coefficients
$$
v_{2k+1}=(1-r^2)^{3/4}\frac{\sqrt{(2k+1)!}}{2^k k!}r^k .
$$
This follows by solving the ground recurrence and applying the conjugate creation operator. For comparison the ordinary first level receives $\int(x^2/2)e^{-x^2/2}d\gamma(x)=1/(4\sqrt2)$.

## Cost if a ladder is supplied

On the cyclic span suppose the levels are $0,c,2c,\ldots$ with no degeneracy, ground $e$. For each cutoff $j$ the probability above step $j$ is at least $\sum_{k>j}\mu_k$. One ordered eigenbasis attains these bounds simultaneously. Positivity permits summing the tails, giving minimum mean action $c\sum_{k\ge1}k\mu_k$. The sum converges by interlacing. On this span $\rho$ is faithful since the Gaussian has full support and the orbit is continuous. The sorted positive eigenvectors therefore fill the complement. Extra unused directions can turn a ladder minimum into an infimum if they too must be assigned finite indices. The numerical value is [about $0.417952c$](level-ladder.csv) per launch versus $c/2$ for the ordinary oscillator. Control work, storage frequency, and the source of the step are outside this optimization.

## Escape routes

* At zero coupling $S=0$ and conditioning fails. Two dimensions suffice for $b(x)=\cos^2(x/\sqrt2)$, agreeing at zero through second order. It recurs, unlike the calibrated law.
* Assigning $cQ$ as the action observable makes every signal have value $c$ by definition, with infinite degeneracy. A fixed unitary change of coordinates preserves the bounds. Ignoring a coupled memory can drastically undercount the degeneracy. A return test on a whole subspace or a mixed initial detector changes the Gram argument.
* Allow a rotation with first column $(e^{-x^2/4},\operatorname{sgn}(x)\sqrt{1-e^{-x^2/2}})$, completed by its real quarter turn. It is continuous and unitary at every $x$, with the calibrated blank law and a single orthogonal state. It fails the translation composition law. It inserts both the response and the spectrum. Classically one can sample the same input quadrature, toss a coin with that blank probability and pay $c$ from a reservoir on signal.
* Reading the bit and then preparing a fresh excited system changes the time and system being measured. Reversible preparation must send the prior state information elsewhere. Dissipation or a discarded memory needs its own accounting.

The obstruction is conditional. It derives neither the probability postulate nor an elementary action scale.
