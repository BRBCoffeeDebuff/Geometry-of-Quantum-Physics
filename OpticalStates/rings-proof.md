# 38W · A shared light mode and the cost of two deposits

[Physical picture](rings.md) · [Literature checkpoint](rings-protocol.md) · [Independent checks](rings-check.md)

## Matched inputs and different receivers

Use [38U units](debit-proof.md). One circular mode $a$ has number $N=a^\dagger a$. Each periodic angle has integer momentum $P_i$ in units of $\hbar$ and forward shift $S_i=e^{i\theta_i}$. Start all rings at momentum zero. For fixed calibrated amplitudes $\sum_i|u_i|^2=1$ define
$$
L=\sum_i P_i,\qquad E_\eta=(1-\eta)\sum_i P_i^2+\eta L^2,\quad 0\le\eta\le1,
$$
$$
H=N+E_\eta-gB,\qquad B=\sum_i (u_i aS_i+\bar u_i a^\dagger S_i^\dagger).
$$
Keep $\eta$ fixed before, during and after each run. No work of changing the installed apparatus is included. The pulse switches the exchange on for $T=\alpha/g$, then off. A common phase may be added to all links between pieces. For one constant phase the forward sign in the propagator is positive imaginary. Reversing an individual link phase is a change of angle origin. All static link phases are removable by $\exp(i\sum_i\arg u_i P_i)$ and cannot affect the joint momentum law from rest.

All three candidate receiver energies have the same periodicity, permutation symmetry, positive semidefiniteness and value on every one-site momentum axis. The incident temporal waveform and its [boundary filling](clock-proof.md) need not change. Even matching all one-site energies and single-quantum couplings does not fix the off-axis terms. On a number state the incident field has no classical mean waveform from which to infer those terms. An overlap against a clock reference used to calibrate the links is an extra operation. Changing $\eta$ leaves that calibration fixed by construction. A history distance without a receiver interaction law cannot predict the difference below.

## The lattice of resonances

$L+N$ commutes with every piece. In the sector of initial number $n$ use momenta $k\in\mathbb Z^m$ with $\ell=\sum k_i\le n$ and field number $n-\ell$. A forward shift has matrix element $u_i\sqrt{n-\ell}$. Subtract $n$. With $f(s)=s(s-1)$ the free mismatch is
$$
D=E_\eta-L=(1-\eta)\sum_i f(k_i)+\eta f(\ell).
$$
Each term is nonnegative on integers, with zeros exactly at 0 and 1. Write $R$ for the kernel projection and $Q=1-R$. Intersect the following sets with $\ell\le n$.

| Energy law | Resonant momenta | Valid gap on $Q$ |
|---|---|---:|
| $\eta=0$ | $\{0,1\}^m$ | 2 |
| $0<\eta<1$ | $0,e_1,\ldots,e_m$ | $2\min(\eta,1-\eta)$ |
| $\eta=1$ | all signed configurations with $\ell=0,1$ | 2 |

The last set is infinite for $m\ge2$. At every setting, the final oscillator loss is $\ell$ quanta, the ring energy is $E_\eta(k)$ and their difference $D(k)$ is the installed system's free energy change. It equals the mean switch work on averaging. A local reading $k_i$ is angular momentum. When $\eta>0$ the cross energy cannot be assigned independently to each ring. A continuous classical momentum would remove the nonnegative integer gap.

## Control of all omitted states, including the singular endpoint

Let $b=\sum_i|u_i|\le\sqrt m$, $Y=\|D\psi\|$ for unit $\psi$. Since $-\ell\le D$,
$$
\|B\psi\|\le 2b\sqrt{n+1+Y}.
$$
This gives infinitesimal relative boundedness on the diagonal domain and self-adjoint evolution as in [38U](debit-proof.md), also for the infinite degeneracy. On any one constant segment $\sqrt{n+1+Y}$ grows by at most $2gb$, by conservation of $\|(D-gB)\psi\|$ and the two triangle inequalities. Thus after $d$ pieces starting on $R$,
$$
Y\le Y_d=4dgb(\sqrt{n+1}+dgb),\qquad
\|Q\psi\|\le Y_d/\Delta,\qquad
0\le\langle D\rangle\le Y_d^2/\Delta ,
$$
where $\Delta$ is the table's gap. The sum of absolute mean switch energies is at most $4dgb(\sqrt{n+1}+2dgb)$, counting both ends and both sides of each internal switch. Final momentum need not be close to a one-site mark even when the net work is small if the kernel is too large.

For one segment on a unit vector in $R$, $\|QBR\|\le2b\sqrt{n+1}$. Variation of constants within $R$ bounds the projected error by $2\alpha b\sqrt{n+1}\,Y_1/\Delta$. Add the orthogonal leakage in quadrature. Telescoping over $d$ segments of equal area with ideal factors on the right yields the norm bound
$$
\|\psi_{\rm full}-\psi_{\rm resonant}\|
\le \frac{dY_1}{\Delta}\sqrt{1+4\alpha^2 b^2(n+1)} .
$$
This proves convergence for fixed $m,n,\eta,\alpha,d$ with $g\downarrow0$. It does not justify a common small strength for every $\eta$ in the open interval. Indeed the near-endpoint gaps vanish. Finite-duration probabilities are continuous in $\eta$ for the square pulse, including at the endpoints. One justification uses the common finite-support core for the diagonal operators and their relatively bounded perturbations. Generator convergence on that core gives strong resolvent convergence and hence strong convergence of the unitary groups. Taking $g\downarrow0$ first can give discontinuous answers.

## The middle case gives the usual bright direction

For $n\ge1$ the normalized $|u\rangle=\sum_i u_i|e_i;n-1\rangle$ is the only directly reached direction from $|0;n\rangle$ within $R$. The notation displays the remaining number. The coupling between these two vectors is $-g\sqrt n$. All other one-site directions are dark. Therefore in the resonant problem
$$
\Pr(k=e_i)=|u_i|^2\sin^2(\alpha\sqrt n),\qquad
\Pr(k=0)=\cos^2(\alpha\sqrt n).
$$
The same formula holds at $\eta=0$ if $n=1$ because the field has no second excitation. The statement is a probability under an assumed joint measurement. Before readout the atom-like state is a superposition. The extra interaction suppresses further transitions. It supplies no random choice of receiver.

For fixed $0<\eta<1$ one may apply the known [tripled sequence](debit-proof.md) on that bright pair. For $K=3^s$, $d=K^2$, $g=K^{-4}$, $\alpha=\pi/(2\sqrt K)$ the error above is $O_{m,\eta}(K^{-3/2})$ uniformly for $1\le n\le K$. Its ideal blank amplitude is bounded by $e^{-\pi^2 K/8}$. Thus the limiting single-step rates are $|u_i|^2$ on each fixed occupied input. The switch bound vanishes on each fixed finite-mean preparation by domination, while duration diverges as $K^{11/2}$. This conditional conclusion imports the cross interaction. It does not exclude alternative controls on a finite set of inputs.

## Independent rings retain the two-step channel

At $\eta=0$ the projected model is precisely [inhomogeneous Tavis–Cummings](rings-protocol.md). For two equal links and $n\ge2$, from rest the accessible symmetric triple has forward matrix elements $\sqrt n,\sqrt{n-1}$ in $B$. These connect rest to one symmetric mark and then to both marks. Set $\Omega=\sqrt{2n-1}$. Cubing this tridiagonal matrix gives $\Omega^2$ times itself. Exponentiation gives
$$
P_{\rm single}=\frac{n}{2n-1}\sin^2(\alpha\Omega),\qquad
P_{11}=\frac{n(n-1)}{(2n-1)^2}(1-\cos(\alpha\Omega))^2 .
$$
At $n=2$ no single constant pulse area reaches a single-mark probability above $2/3$ in the resonant problem. This includes all areas fixed before the weak limit. The area $\pi/2$ gives $P_{11}=0.81300308$. Double transfer costs no extra work here.

For unequal links, remove phases and write $u=(\sqrt p,\sqrt{1-p})^t$ and $v=(\sqrt{1-p},\sqrt p)^t$. The one-step vector $s(\alpha)$ solves $s''=-M s$ with $M=nuu^t+(n-1)vv^t$, $s(0)=0$, $s'(0)=i\sqrt n\,u$. Thus the next cubic term is $-i\sqrt n\,\alpha^3 M u/6$. The part along $v$ changes the location law for generic $0<p<1$ away from equality when $n>1$. At a missing link the return via two sites vanishes. No hidden selector is used.

## Why total momentum alone fails

For two equal links at $\eta=1$, use the two angle representation. Write $z=(e^{i\theta_1}+e^{i\theta_2})/\sqrt2$ and $c=\alpha\sqrt n$. The resonant subspaces have total Fourier degree zero and one. Multiplication by $z$ takes the former to the latter, and its adjoint multiplies by $\bar z$. Starting with the constant wave, the two components become
$$
\cos(c|z|),\qquad i z\,\sin(c|z|)/|z|,
$$
with continuous extension at zero. This follows directly by expanding the exponential. Their zeroth and individual forward Fourier coefficients are $J_0(\sqrt2 c)$ and $iJ_1(\sqrt2 c)$, respectively. To verify, average the cosine over the relative angle using $|z|=\sqrt2|\cos((\theta_1-\theta_2)/2)|$. Differentiate the average with respect to $c$ and use symmetry of the two links to obtain either forward coefficient. Hence
$$
P_{00}=J_0(\sqrt2 c)^2,\qquad
P_{\rm single}=2J_1(\sqrt2 c)^2,\qquad
\Pr(\ell=1)=\tfrac12(1-J_0(2\sqrt2 c)).
$$
The last expression includes configurations such as $(2,-1)$. It is not the local single-step probability. For two incident excitations at the calibrated area, 74.54% of the limiting probability lies outside rest and the two desired marks. Replacing the total-momentum subspace by one state per total would erase this failure.
