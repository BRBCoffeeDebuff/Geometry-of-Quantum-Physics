# 33Q · From Gaussian transition probabilities to a phase kernel

[Reader explanation](rigid.md) · [Literature and protocol](rigid-protocol.md) · [The phase required in 33P](three-proof.md)

## Assumptions and conclusions

Let $E$ be a real Hilbert space of labels. Its norm already includes a calibrated conversion into dimensionless squared action. Assign a pure complex Hilbert ray to each $x$ in an open ball about zero. Assume the pairwise transition law
$$
|\langle\psi_x,\psi_y\rangle|^2=\exp(-\|x-y\|^2).
$$
Vectors have unit norm, the inner product is linear in the second slot and phases are chosen to have positive overlap with $\Omega=\psi_0$. We assume neither a differentiable labeling nor a form of the phase. The exact Gaussian law on this domain is a strong premise.

**First result.** All the kernels are precisely
$$
K(x,y)=\exp[-\|x-y\|^2/2+i(Bx,y)]
$$
for a real skew-adjoint contraction $B$ on $E$. No clock is needed for this assertion.

**Second result.** Let $R_t$ be a strongly continuous orthogonal group on labels. Suppose $U_t=e^{-itH}$ carries each ray to that of $R_t x$ and $H$ is bounded below, with the vacuum eigenvalue subtracted. On the moving subspace the same assumptions force the imaginary form. In particular, for
$$
E=L^2(\mathbb R,ds;\mathbb R^m),\qquad (R_t x)(s)=x(s+t)
$$
with any finite $m$, it is
$$
B=J,\qquad\widehat{Jx}(\omega)=-i\,\mathrm{sgn}(\omega)\hat x(\omega),\qquad
\hat x(\omega)=\int x(s)e^{-i\omega s}\,ds .
$$
The pure-state span is then equivalent to the ordinary coherent-state span. A stationary real sector, if present in other groups, retains an arbitrary skew contraction within that sector. Reversing the physical advancement reverses the sign on the moving sector. No propagation rule, ray postulate, probability law or absolute quantum scale is proved here.

### 1. Why arbitrary nonlinear phases are impossible

Let $P_x$ be the rank-one projector onto the labeled ray. In the real Hilbert space of self-adjoint Hilbert–Schmidt operators its inner product with $P_y$ is exactly the measured transition probability. For fixed $x$ put
$$
W_x(t)=e^{t^2\|x\|^2}P_{tx}.
$$
For real $t,s$ with these labels in the ball,
$$
(W_x(t),W_x(s))_{\rm HS}=e^{2ts\|x\|^2}.
$$
This is the real Gram kernel of the sequences
$$
w_x(t)=\left((\sqrt2\|x\|t)^n/\sqrt{n!}\right)_{n\ge0}.
$$
For $x\ne0$ their span on any interval around zero is dense in real $\ell^2$, since a sequence orthogonal to all would give an entire power series zero there. The Gram identity gives an isometry carrying these sequences to the specified $W_x(t)$. Complexifying that real isometry gives an entire extension $W_x(z)$ with Hilbert–Schmidt norm $e^{\|x\|^2|z|^2}$. At zero label the extension is constant. Complexification is legitimate here since self-adjoint Hilbert–Schmidt operators have real mutual trace products. The extension need not be a projector off the real axis.

Consequently $V_x(z)=W_x(z)\Omega$ is entire, has norm bounded by the same exponential, and for real in-domain $t$ is
$$
V_x(t)=e^{t^2\|x\|^2/2}\psi_{tx},\qquad
\langle\Omega,V_x(t)\rangle=1 .
$$
The gauge and regularity of these representatives follow from the projectors. Define the two-variable entire function
$$
F_{xy}(s,t)=\langle V_x(\bar s),V_y(t)\rangle .
$$
On the real rectangle its squared modulus is $e^{2st(x,y)}$. Applying the identity theorem successively in the two variables gives
$$
F_{xy}(s,t)\overline{F_{xy}(\bar s,\bar t)}=e^{2st(x,y)}
$$
everywhere. In particular it has no zeros. Also $F_{xy}(0,t)=F_{xy}(s,0)=1$.

For completeness, take any complex $s,t$ and restrict to $\zeta\mapsto F_{xy}(\zeta s,\zeta t)$. It has an entire logarithm $L$ with $L(0)=0$. The norm estimate bounds its real part from above by $C|\zeta|^2$. The product identity and the estimate at the conjugate arguments supply the same type of lower bound. For $n\ge1$, the $n$th Taylor coefficient of $L$ times $r^n$ is twice the $n$th Fourier coefficient of $\operatorname{Re} L(re^{i\vartheta})$. Sending $r$ to infinity kills all coefficients above degree two. The two identities on the axes eliminate the constant, linear and pure quadratic terms. The remaining mixed coefficient is $\langle V_x'(0),V_y'(0)\rangle$. Evaluating at $\zeta=1$ proves
$$
F_{xy}(s,t)=\exp(st\langle Tx,Ty\rangle),\qquad Tx=V_x'(0).
$$
Taking real parts of the mixed coefficient gives $\operatorname{Re}\langle Tx,Ty\rangle=(x,y)$. Define the derivative along every real direction using small enough $t$. Thus $T$ is real linear and isometric, as one checks by expanding the squared norms of differences such as $T(x+y)-Tx-Ty$. The imaginary part is a bounded real antisymmetric form $(Bx,y)$ by Cauchy–Schwarz and Riesz representation. This proves the asserted necessity. In particular the conclusion is local in label size, despite using complex arguments in the proof.

Conversely $Q(x,y)=(x,y)+i(Bx,y)$ is a positive complex Gram kernel. For real linear combinations $u,v$ of labels, the quadratic form on complex coefficients is $\|u\|^2+\|v\|^2-2(Bu,v)\ge0$. Its entrywise exponential is positive by the tensor powers or the Schur product theorem. Multiplying its rows and columns by $e^{-\|x\|^2/2}$ gives the required unit-diagonal kernel. Equivalently take exponential vectors of a Hilbert realization of $Q$. This construction verifies sufficiency and does not enter the necessity argument.

### 2. Why even a finite lower bound fixes the orientation

The invariant vacuum ray is a clock eigenray. Subtract its eigenvalue so $U_t\Omega=\Omega$. Vacuum-positive phases give $U_t\psi_x=\psi_{R_t x}$ and differentiation gives $U_t Tx=T R_t x$. In particular $B$ commutes with the label evolution.

For fixed $x$ inside the ball let $\nu_x$ be the positive spectral measure of $H$ in the vector $Tx$, of mass $\|x\|^2$. From the first result
$$
\langle\psi_x,U_t\psi_x\rangle
=\exp\left[\int(e^{-it\lambda}-1)\,d\nu_x(\lambda)\right].
$$
By uniqueness of Fourier transforms of finite measures the spectral measure of the **prepared** vector is
$$
e^{-\|x\|^2}\sum_{n\ge0}\frac{\nu_x^{*n}}{n!},\qquad \nu_x^{*0}=\delta_0 .
$$
If $\nu_x$ assigned positive mass to $(-\infty,-a]$ for any $a>0$, the $n$th summand would assign positive mass below or at $-na$ for every $n$. No cancellation is possible. Thus a finite lower bound on $H$ suffices to put every tangent vector in the nonnegative spectral subspace. Scale any direction into the ball. Neither a number operator nor a vacuum ground-state postulate was used. The conclusion concerns the prepared span only.

Now $q_{xy}(t)=\langle Tx,U_t Ty\rangle$ has spectral support in $[0,\infty)$ in the convention $e^{-it\lambda}$. Its real part is the given function $(x,R_t y)$. On the moving subspace there is no zero atom. Indeed the average of $U_t Tx$ over a long interval equals $T$ applied to the corresponding average of $R_t x$, which tends to zero there by the mean ergodic theorem. A positive-frequency-support **complex measure** away from zero is determined by its real time trace. The latter has spectral measure one half the original plus one half its reflected conjugate, on disjoint half-lines. At zero the imaginary part is undetermined.

For the line, $q_{xy}(t)=(x,R_t y)+i(Jx,R_t y)$ has exactly the required support. In the $s$ Fourier integral the factor $1-\operatorname{sgn}\omega$ selects $\omega<0$, so the time factors are $e^{-it|\omega|}$. The sign is tied to the stated advancement convention. No $L^2$ stationary mode exists on the line. Uniqueness gives $B=J$ there. Equivalently on one plane with $R_t z=e^{-it}z$, $\langle Tz,Tw\rangle=\bar z w$ and $Jz=iz$. Stationary and moving sectors do not mix because $B$ commutes with $R_t$. An example with a two-dimensional stationary sector and $B=0$ there has positive energy and no rotation of its stationary labels.

Matching the kernel gives an isometry on linear combinations of prepared kets by their Gram matrices. Its extension identifies their closed span with the exponential-vector realization. Even a ball is total in that realization on the complex span of the tangent vectors. Orthogonality to all those vectors kills every homogeneous Taylor coefficient by real scaling and polarization. Additional unused Hilbert sectors remain arbitrary.

### 3. Domain, failures and diagnostics

The analytic argument needs exact transition data. Along each included direction a sequence of allowed amplitudes accumulating at zero already suffices if the overlaps between **every pair** of the included labels are known. The same isometry and identity arguments work on that product of sequences. The real tangent isometry first extends from the included directions to their real span by Gram preservation. For the clock conclusion this set of preparations must be closed under the actual continuous clock action or an equivalent covariance premise supplied. A few measured overlaps cannot establish either exact law. No stability theorem for approximate data is asserted.

On one moving plane the contraction is $B=cJ$ with $|c|\le1$. Put complex amplitudes $\sqrt{(1+c)/2}\,z$ and $\sqrt{(1-c)/2}\,\bar z$ in two independent oscillator modes. The overlap is $e^{-|z-w|^2/2+ic\operatorname{Im}(\bar z w)}$. With generator $N_1-N_2$ every choice advances the correct labels. For $c<1$ its sampled energy law is a difference of independent Poisson counts with an unbounded negative tail. At $c=1$ only the first mode is used. Restrict to its prepared span or choose positive energies on the unused sector.

* On an $M$-point period grid one can instead use the **positive** generator $N_1+(M-1)N_2$ with the very same twisted preparations. It is indistinguishable at every sampled clock time. Halfway to the next sample it fails to advance the second label correctly. [Aliases](rigid-alias.csv).
* At $c=1.1$ the unit circle sampled at five equally spaced points still has a positive Gram matrix with least normalized eigenvalue .000523. Eight points give a negative value −.017813. A phase outside the contraction bound can pass a finite check. [Grids](rigid-grid.csv).
* On a line the extra phase $.2xy(x-y)$ preserves pair moduli. At five equally spaced points in $[-2,2]$ the least eigenvalue is .08239. At seven the [explicit direction](rigid-vector.csv) gives a negative form about −.000807. [All cases](rigid-phase.csv). Small negative values near roundoff are flagged separately.
* [Independent number-basis construction](rigid.py) checks both the two-mode overlap and the three-register cyclic expectation. The initial reverse permutation gave the conjugate sign and failed the assertion. The stated forward permutation sends $|a,b,c\rangle$ to $|b,c,a\rangle$. The [cutoff scan](rigid-cutoff.csv) separates missing number sectors from [angle aliasing](rigid-grid.csv). At 32 excitations per mode and 128 angles the checked discrepancies are below $10^{-8}$. No data were fitted.

The direction of time is physical input. The width of the Gaussian remains an independent dimensional calibration. A Gaussian pair law for all labels is much stronger than its quadratic approximation near the diagonal.
