# 28J · A bound for every duration

[Finding](sweep.md) · [Comparison and screening](sweep-protocol.md) · [Evolution enclosures](sweep_bounds.py) · [Matrix certificate](sweep_cert.py)

The problem looks like optimizing three pulse durations and several phases. Leave the first pulse completely free. What remains is a quadratic form in two numbers, the sizes of the first pulse's survival and transfer amplitudes. Showing that a two-by-two matrix is positive definite everywhere finishes the proof.

## Theorem and scope

Use the [28B stimulated oscillator](bright.md), two equal links, vacuum seed, three fresh source-column registers, no reset, loss, readout or extra interactions before analysis. Use the [28G score](robust-proof.md). A local plate may give the transferred part of each register any common phase relative to its full-source part. The second and third launches follow the specified tied sweep, with any nonnegative durations B and C. The first launch may have arbitrary normalized complex survival and bright-transfer amplitudes, with the same creation isometry. Then

$$
\boxed{\langle S\rangle< -0.010.}
$$

This is a computer-assisted bound. It includes all local phase choices above, and hence the original optimization over just the final phase. It also holds for classical mixtures of allowed runs. It does not allow a conditional phase on a pair, an arbitrary change of local basis, free waveform shaping, or different transition matrix elements.

## Step 1 · Two amplitudes per previous total

With j prior transfers and normalized pulse time $s\in[0,1]$, solve $i\psi'=T H_j(s)\psi$ from $(1,0)$. Remove the scalar trace term. The traceless Hamiltonian is

$$
H_j=zZ+x_j X,\quad z=.7s^2(3-2s)-.35,\qquad x_j=.4\sqrt{(j+2)/2}\sin^2(\pi s),
$$

where X and Z are Pauli matrices. The removed phase is common to all histories. Write $(f_j(T),g_j(T))$ for the final column. The symmetry $H_j(1-s)=XH_j(s)X$ and real symmetry imply $U=XU^{\mathsf T}X$ by reversing a time-sliced product. Its diagonal entries are equal and are complex conjugates since $U\in SU(2)$. Thus $f_j$ is real. The $g_j$ generally have phases. This known [reflection identity](sweep-protocol.md) is important below.

Let the first column be $(p,q)$ and write

$$
(b,e)=(f_0(B),g_0(B)),\quad (d,h)=(f_1(B),g_1(B)),
$$

$$
(c,j)=(f_0(C),g_0(C)),\quad (r,l)=(f_1(C),g_1(C)),\quad
(k,n)=(f_2(C),g_2(C)).
$$

Here j in the tuples denotes an amplitude. By the [common direction reduction](train.md), the ordered label factor has unit trace on each count sector. The score uses the same matrix on every ordered label list. Its expectation is exactly the scalar history calculation. The empty and complete histories have amplitudes $pbc,qhn$. The vectors by site of transfer and site of the missing transfer are respectively

$$
(X_1,X_2,A)=(qdr,per,pbj),\qquad
(Y_1,Y_2,D)=(pel,qdl,qhk).
$$

A local phase on register i multiplies every history with bit i active. The term $X_1\bar A-D\bar Y_1$ acquires only the common phase for site 1 relative to site 3. Its modulus is

$$
|pq|\,|G|,\qquad G=dbr\bar j-\bar e h k\bar l.
$$

The second such term $X_2\bar A-D\bar Y_2$ has modulus at most $|p|^2|ebrj|+|q|^2|dhkl|$. The remaining off-diagonal terms $\tfrac12\mathrm{Re}(X_1\bar X_2+Y_1\bar Y_2)$ are bounded above by $|pqde|/2$. These inequalities keep the crucial minus sign inside G. A phase gate acting only on the two early transfers changes that sign.

## Step 2 · A two-by-two test

Substitute the diagonal costs of 28G, including −1/2 for both end histories. Using normalization and $\gamma=\sqrt3/2$ gives

$$
\begin{aligned}
P &=1/4+|e|^2/2+|bc|^2/4-\gamma|ebrj|,\\
Q &=1/4+|d|^2/2+|hn|^2/4-\gamma|dhkl|,\\
W &= |ed|/2+\gamma|G|,\\
\langle S\rangle &\le -P|p|^2-Q|q|^2+W|pq|.
\end{aligned}
$$

For $\eta=.010$ it suffices to prove

$$
P>\eta,\quad Q>\eta,\quad 4(P-\eta)(Q-\eta)>W^2.
$$

Indeed the matrix with diagonal $P-\eta,Q-\eta$ and off-diagonal $-W/2$ is then positive definite, and $|p|^2+|q|^2=1$. These are sufficient conditions, so failure of a larger requested margin would be inconclusive.

## Step 3 · Unbounded durations

Suppress the occupation index. Let $\rho=\sqrt{x^2+z^2}$, $\theta=\arg(z+ix)$ continuous from π to zero. Rotate the state with the instantaneous eigenbasis. The generator becomes $T\rho Z-\theta'Y/2$ up to the orientation convention. The starting state is the lower eigenstate. At both ends $\theta'=0$. A further rotation about X by angle $\arctan(\pm\theta'/(2T\rho))$ diagonalizes this generator and is the identity at both ends. Its derivative contributes the only off-diagonal term, of norm half the absolute angle derivative. Duhamel comparison with the diagonal evolution therefore bounds the amplitude of missing the final lower state by

$$
|f(T)|\le \frac{1}{T}\int_0^1|v'|\,ds,\quad
v=\frac{zx'-xz'}{4\rho^3},\qquad
v'=\frac{(zx''-xz'')\rho^2-3(zx'-xz')(xx'+zz')}{4\rho^5}.
$$

The [first program](sweep_bounds.py) encloses these derivatives on 1,024 equal cells by rational intervals. Each sine or cosine at $2\pi s$ uses its midpoint value enlarged by $\pi/1024$, and z by $1.05/2048$. The derivatives use their explicit polynomials or the same trigonometric enclosures. The interval library and Taylor remainders are described in [28I](hidden-proof.md). All cells have $\rho^2>.09$. Upper sums for the integrals are below 12.211, 13.419 and 14.294 for occupations 0, 1 and 2. Thus for $T\ge64$ one may take $|f|\le15/64$ and $.972<|g|\le1$. Phases in this tail can be completely arbitrary.

## Step 4 · Finite durations, with explicit errors

For $T\in[0,64]$ partition duration into 4,096 cells of width 1/64. At each center integrate with $N=1024$ equal steps of the normalized time s. The following bounds apply to all three Hamiltonians. We give the error accounting because ordinary floating point integration cannot certify a continuum.

* $\|H\|\le .7$, $\|H'\|\le 2.1$, $\|H''\|\le13$ by the Euclidean length of the two Pauli coefficients. The duration derivative of the final column has norm at most $\int\|H\|ds\le\sqrt{\int z^2ds+\int x^2ds}\le\sqrt{119/2000+3/25}<.43$. This costs at most $.43/128$ per time cell.
* Freezing H at the midpoint of each step costs at most $[13T/24+(.7)(2.1)T^2/6]/N^2$ in operator norm. In the Duhamel integral subtract the midpoint Hamiltonian. Its quadratic Taylor remainder integrates to at most $13/(24N^3)$ per step. The linear term integrates to zero for constant left and right propagators. Replacing these by their midpoint values costs at most $2(.7)T|s-s_{\rm mid}|$ in the two unitary factors together. Integrate the resulting square, multiply by T, and sum the N steps.
* For the frozen step put $u=(T/N)(z,x)$. Approximate the exponential by $(1-|u|^2/2)I-i(1-|u|^2/6)(u_1Z+u_2X)$. Unitarity bounds the Taylor remainder by $(.7T/N)^4/24$. Fixed-point scale $R=10^9$ is used for the two components and the state. The initial midpoint coefficients have errors below $2/R$. Multiplying by $T/N\le1/16$ and flooring gives component errors below $1.125/R$ in u. With $|u|<.045$, the floored squared norm error is below $1.2/R$. The scalar coefficient error is below $2/R$ and the two vector coefficient errors below $3/R$ each including the final floors. The program allows $12/R$ for the whole operator. The four real state components add less than $2/R$ in norm per step. Products and three-term sums fit signed 64-bit arithmetic since the state entries stay within $2R$, scalar factor at most R and vector coefficients below $.05R$. The code checks the state range at each step.
* With $a=(.7T/N)^4/24+12/R$, the accumulated Taylor and fixed-point error is at most $N(a+2/R)/(1-Na)$, by solving the recurrence for an approximate step of norm at most $1+a$. The [second program](sweep_cert.py) adds all three error sources as fractions. The amplitude radius is below .0035 up to duration 16 and .0046 up to 64. The earlier pair-only screen used .007. Projecting the computed f to its real part cannot increase its error. The [saved cells](sweep-cells.csv) contain integer centers scaled by R. Cells are zero-based, with duration $(i+1/2)/64$ at the center.

## Step 5 · Covering the plane

Start with the four products of finite and tail ranges for B and C. For each rectangle lower-bound P and Q and upper-bound W using the individual magnitude ranges. All quantities entering products of magnitudes are nonnegative. Use integer square roots rounded outward, $\gamma<.866025404$ and outward division in the determinant test. First try the triangle bound on G. Where that fails, keep the signed complex difference at a representative pair of stored centers. For each of its two products with factors bounded in disks $|z_i-m_i|\le d_i$, the change in the product is bounded by

$$
\prod_i(|m_i|+d_i)-\prod_i |m_i|.
$$

Use the maximum center deviation across the rectangle plus the step-4 radius for each disk. Expand the expression into nonnegative terms to see why rounding the center moduli upward is safe. For tails the triangle bound suffices after subdivision of the finite coordinate. The program splits a longest finite side until the strict determinant test succeeds or an indivisible failure raises an exception.

The [certificate](sweep-cert.csv) uses **3,266 rectangles**, covering exactly $(4096+1)^2$ pairs of cells including both tails. There were no failed cells. The intermediate trials at margins .020, .015 and .012 left unresolved cells near $B=1.5$ to 1.83 and $C=10.6$ to 10.9. They do not disprove those stronger margins. We keep .010. Run the two programs in order with assertions enabled. The independent [floating point experiment](sweep.py) is unnecessary for the proof.

This is a ceiling for a particular observable on this dynamical family. Positivity on some other witness, or three-party entanglement undetected by this one, remains possible.
