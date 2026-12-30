# Three ways to leave the same oscillator behind

[Guide](turnerase.md) · [Search and comparison](turnerase-protocol.md) · [Checks](turnerase-check.md)

## The exact common return

Let $[Q,P]=i$. Write $W(x,p)=\exp[i(pQ-xP)]$. These coordinates are quadrature shifts and coherent amplitudes are $(x+ip)/\sqrt2$. Take one splitter with power transmission $0<t<1$ and $L=1-t$. Before the splitter the three source alternatives kick the memory by $r_j/\sqrt L$, where $r_0=0,r_1=(a,0),r_2=(0,b)$. Afterwards kick the kept output by $-\sqrt{t/L}\,r_j$. The only branch-dependent action left on the joint waves is respectively

$$
D_0=I,\quad D_1=U=e^{-iaP},\quad D_2=V=e^{ibQ}
$$

on the **lost** output. Indeed the splitter distributes displacements linearly and each cancelling shift is collinear with the shift it inverts. The source retains orthogonal labels. Start in their uniform superposition. Allow any independently prepared memory and retained partner, any common final measurement on the retained systems and outcome-dependent diagonal phases on the source. Score every result by the probability of projecting the source back onto its input.

With unbounded preparation the supremum is

$$
F(a,b)=\frac19\|I+U+V\|^2,\qquad UV=e^{-iab}VU .
$$

It is one precisely when $ab\in2\pi\mathbb Z$. At $ab=\pi$ modulo $2\pi$ it is $2/3$. This is the norm of the off-diagonal hopping operator of a magnetic honeycomb model in [the literature](turnerase-protocol.md). The physical question here is why the accessible protocol has exactly that norm.

### Upper bound

Imagine the final measurement performed on the blank state without any kicks. Conditional on its outcome $y$ the lost mode has some state $\rho_y$ and the outcome law is independent of branch. As the shifts act only there, the actual conditional source return is

$$
\operatorname{Tr} \rho_y B_y^\dagger B_y/9,\qquad
B_y=I+e^{i\theta_y}U+e^{i\phi_y}V .
$$

Both phases can be absorbed by conjugating by a displacement if $ab\ne0$. If one shift vanishes, use the trivial bound one. Averaging proves the upper bound for all preparations including mixed ones. To approach one, a sequence of unit vectors must have all three translated vectors approaching one another in norm by the parallelogram identity for their sum. Then $UV$ and $VU$ approach one another on these vectors. Their fixed commutator phase must be one. Each isolated pair instead has supremum one by concentrating a wave near one eigenphase of its single relative shift.

### Sharpness without touching the lost field

Use [48D's two-mode seed and decoder](sumloop-proof.md). The unshifted lost mode $d$ and retained mode $f$ are a two-mode squeezed vacuum with $N=nL$ excitations each. Append any finite-energy test wave $\psi$ on a local meter $m$. Measure the commuting pair $Q_m-Q_f,P_m+P_f$ and let the outcome be $y$. Applying displacement $W(y)$ to the conditional blank of $d$ would give, on average, the test state blurred by independent Gaussian noise of variance

$$
\nu=(\sqrt{N+1}-\sqrt N)^2
$$

in each quadrature. To see this, the two output readings in this **hypothetical** corrected state are $Q_m+(Q_d-Q_f)$ and $P_m+(P_d+P_f)$ in characteristic functions. The commuting noises have exactly this Gaussian law and are independent of $m$. This is standard unit-gain continuous variable teleportation.

No displacement of $d$ is performed. In the expression for the return, replace $B_y$ by $W(y)^\dagger (I+U+V)W(y)$. This requires only two adjustable phases on the source. Thus the averaged expression uses exactly the blurred test state. For a relative shift $\xi$ its characteristic is multiplied by $e^{-\nu\|\xi\|^2/2}$. Let $n$ grow and use finite-energy vectors approaching the operator norm, possible by density. This attains the supremum as a limit. Finite energy, locality of the readout and the stability of phase calibration still matter. This is a statement about correlations. Unconditional statistics in the lost port are independent of the readout choice.

## A finite cell for a rational area

For $ab/(2\pi)=p/q$ in lowest terms with positive $a,b$, take $X$ to shift residue $m$ to $m+1$ modulo $q$ and $Z_{mm}=e^{2\pi i pm/q}$. The norm above is the maximum of $\|A\|$ before squaring and dividing by nine, with

$$
A=I+e^{i\theta}X+e^{i\phi}Z .
$$

To justify the reduction, write the position as $x_0+ma$ with $0\le x_0<a$ and take a Fourier transform over blocks of $q$ integers. Translation is a cyclic shift with a boundary phase spread equally among the links by a diagonal basis change. The other operator is diagonal with offset phase $b x_0$. The spectrum repeats under phase shifts of $2\pi/q$ by conjugating with powers of $X,Z$. The continuous cell family therefore covers both phase parameters, and roundoff at an isolated maximum is immaterial to the essential supremum. Equivalently approximate each cell by narrow peaks with a slowly varying envelope and coefficients $e^{-im\theta}v_{m\bmod q}$ at $ma+\phi/b$. For $q=1$ both phases can align, giving the commuting result. A vanishing side is covered by a single approximate eigenvector.

In the characteristic polynomial of $A^\dagger A$ only the constant term can depend on the phases. Traces of powers $k<q$ have only harmonics up to $k$ in either angle and period $2\pi/q$. Newton identities give the assertion. By the cyclic determinant expansion for $q>1$ (and directly for $q=1$),

$$
\det(A^\dagger A)=|1-(-1)^q(e^{iq\theta}+e^{iq\phi})|^2 .
$$

The largest root is maximized by making the constant term as small as possible. At the old largest root the new polynomial is nonpositive, and at infinity it is positive. Use both angles zero for odd $q$, and $\theta=-\phi=\pi/(3q)$ for even $q$. At half turn $q=2$ the squared singular values then have sum six and product zero. Thus $F=6/9$. At one third of a turn the same small matrix gives .712386.

## Stability of the half-turn obstruction

Let $\omega=e^{-iab}$, $\delta=|1+\omega|$, $Z'=U^\dagger V$, $H=\Re U+\Re V+\Re Z'$ where $\Re$ denotes Hermitian part. Then $(I+U+V)^\dagger(I+U+V)=3I+2H$. Each mixed anticommutator in $H^2$ has norm at most $\delta$ since each unitary pair, including adjoints, commutes up to $\omega$ or its conjugate. The three squares sum to

$$
\tfrac32 I+\tfrac12\Re(U^2+V^2+\omega U^{\dagger2}V^2).
$$

At coefficient $-1$, the real part on a unit vector $v$ is $3/2-\|v-U^2v-V^2v\|^2/2$. Perturbing that coefficient costs at most $\delta$. Consequently $F\le(3+2\sqrt{9/4+7\delta/2})/9$. This uniform bound avoids assuming operator-norm continuity of individual translations under a calibration change. It controls the area of the two actual lost shifts when output cancellation holds exactly.

## What is quantized here?

Restoring units replaces $ab$ by physical symplectic area divided by $\hbar$. The condition selects areas where classical phase feedback can erase every alternative asymptotically. Every other area is also allowed physically. Nothing in the calculation forces the kick sizes, a detector spectrum or even a net energy deposit. The commutation law already contains the action scale.
