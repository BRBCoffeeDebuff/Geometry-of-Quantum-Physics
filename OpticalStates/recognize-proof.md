# 39U · From a single field component to every readout of its pointer

[Reader](recognize.md) · [Screen](recognize-protocol.md) · [Numerical enclosures](recognize-check.md) · [Low false-alarm theorem](recognize-rare.md)

## 1. Mode and interaction

Use the unit cubic $c(s)=\sqrt{210}s(1-s)(2s-1)$ on $(0,1)$, zero elsewhere. In the [39T convention](matched-proof.md) let
$$
A=35/(48\pi),\quad V=35/(2\pi),\quad D=42
$$
be its free action, vacuum variance as a measuring weight, and squared derivative norm. Use the [38F real coordinate](memory-proof.md) with the Hilbert transform as complex structure. The unit photon mode is $v=D_+^{-1}c/\sqrt A$. The unit mode of the measured field quadrature is $u=D_-c/\sqrt V$. In Fourier coordinates both have the same phase multiplier and positive powers of $|\omega|$ differing by one order, since $D_\pm$ have multipliers $(\pm i\omega)^{1/2}$. The complex inner product is real. Its numerator before normalization is $\int c^2=1$. Thus
$$
b=|\langle u,v\rangle|^2=1/(AV)=96\pi^2/1225.
$$
The state is vacuum or $a^\dagger(v)|0\rangle$, with equal instruments independently prepared on all trials. One photon in this mode has mean free energy $\hbar/(\tau A)$ by the first frequency moment. This is a different illumination from the coherent example of energy $70\hbar/\tau$. It is the mean classical displacement of the coherent pulse that had compact support. Its positive-frequency part extends outside the gate.

Take the [38K unitary](meter-proof.md) $\exp(-i P X_c)$, $[Q,P]=i$, for one pointer initially in a centered pure Gaussian with variances $1,1/4$ and no shear. Its position shifts by $X_c$. Before readout its free motion is suspended. The added mean outgoing field energy is $D\operatorname{Var}P=10.5$ in units $\hbar/\tau$, on either input. The incoming field and initial momentum are independent and the latter has zero mean, so the cross term vanishes. This is an unconditional balance with external controls.

## 2. A classical variable between field and pointer

Write $z=X_c/\sqrt V$ and let $\varphi$ be the unit normal density. Resolving the photon mode along $u$ and its orthogonal complement gives quadrature densities
$$
f_0(z)=\varphi(z),\qquad f_1(z)=(1-b+bz^2)\varphi(z).
$$
The one-excitation wave function in the measured mode is $z$ times the vacuum wave function in this normalization. This [known result](recognize-protocol.md) does not require the photon to have a nonzero field mean.

Trace out the field. By the spectral resolution of $X_c$ the state of the pointer is exactly a mixture of the translated initial states $e^{-i\sqrt V zP}|\psi\rangle$ with these densities. Thus any pointer measurement amounts to a randomized rule on this **one** variable. This simulation proves an upper bound for arbitrary final readout, including additional independent auxiliary systems. It grants no simultaneous measurement of another field component.

For a fixed false-alarm cap $0<d<1$, put $h_d=\Phi^{-1}(1-d/2)$. The likelihood ratio increases in $|z|$, hence reading the quadrature exactly gives optimal probability
$$
T(d,b)=d+2b h_d\varphi(h_d).
$$
For a pointer position reading the standardized output is $Y=(Q+\sqrt V z)/w$ with $w=\sqrt{1+V}$. Under vacuum the conditional expectation of $z^2$ given $Y$ is $1/w^2+(V/w^2)Y^2$. The optimal position test therefore has the same threshold on $|Y|$ and probability $T(d,\eta)$, $\eta=bV/(1+V)$. Orthogonal illumination or no interaction gives equal distributions and power at most $d$. For amplitude-independent input loss with transmission $\xi$ replace $b$ by $\xi b$ everywhere. This formula includes every lost photon.

## 3. The state that a position reading discards

Let $q=(w-1)/(w+1)$, $p_n=(1-q)q^n$, and use oscillator states $|n\rangle$ of the **pointer** whose ground state position variance is $w$. Let $a$ now denote the pointer ladder operator, $X=a+a^\dagger$. In this basis the vacuum and photon output density matrices are
$$
\rho=\sum_n p_n|n\rangle\langle n|,\qquad
\sigma=\sqrt\rho\left[(1-b)I+\frac{b}{w}X^2\right]\sqrt\rho .
$$

To see this, write the normalized oscillator functions as a Gaussian ground state times $\mathrm{He}_n(Q/\sqrt w)/\sqrt{n!}$ using probabilists' Hermite polynomials. The overlap of the translated initial state with level $n$ is
$$
u_n(z)=\left(\frac{2\sqrt w}{w+1}\right)^{1/2}
 e^{-(w-1)z^2/4}q^{n/2}\frac{\mathrm{He}_n(\sqrt w z)}{\sqrt{n!}}.
$$
Indeed the product of the ground-state Gaussians has residual normal mean $w\sqrt V z/(w+1)$ and variance $2w/(w+1)$. Integrating the generating function $e^{x t-t^2/2}$ in the coordinate $x=Q/\sqrt w$ yields $e^{\sqrt{qw}zt-qt^2/2}$. Integrate $u_i u_j$ against $f_0$ and change variable to $\sqrt w z$. Orthogonality gives $\rho$. Under $f_1$ the additional square is $X^2/w$ by the Hermite recurrence. In particular
$$
\sigma_{nn}=p_n[1-b+b(2n+1)/w],\qquad
\sigma_{n,n+2}=p_n q(b/w)\sqrt{(n+1)(n+2)} .
$$
The transpose and these two bands exhaust the entries. Since $\sum p_n(2n+1)=w$ both states have trace one. The off-diagonal terms are measurable in principle. A level counter ignores them.

## 4. Binary decision for the whole pointer

Let $F$ be the yes effect. For $\operatorname{tr}(\rho F)\le d$, $0\le F\le I$, and any $s\ge0$, the [quantum Neyman–Pearson bound](recognize-protocol.md) reads
$$
\operatorname{tr}(\sigma F)\le sd+\operatorname{tr}(\sigma-s\rho)_+ .
$$
Projecting on the positive spectral space is the natural trial. A [finite feasible effect and full upper bound](recognize-check.md) at $d=0.0001$ give
$$
0.0012176002660<p_*(d)<0.0012176002707.
$$
This beats position alone, below 0.001151458. If restricted instead to level decisions, the diagonal likelihood is increasing. For $q^{n+1}\le d\le q^n$, take levels above $n$ and just enough of level $n$. Summing the geometric tail gives $d[1-b+(2n+1)b/w]+2b q^{n+1}/[w(1-q)]$.

At $d=0$ the two quadrature laws are absolutely continuous with respect to each other, so every allowed pointer readout fails. The [general local obstruction](../Fields/local.md) applies beyond this coupling. The finite-window photon and access class studied there differ, so its finite rates cannot be transferred here. Global projection onto the entire incoming photon mode would give unit power at zero false alarms.
