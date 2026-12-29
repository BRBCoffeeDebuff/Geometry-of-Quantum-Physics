# 40P · Two concentration operators and one fixed clock

[Reader](pairtime.md) · [Prior results and design](pairtime-protocol.md) · [Tests](pairtime-check.md)

## From two records to one kernel

Assume a single coherent input of unit norm. The partial sector of [40O](fraction-proof.md) now consists of two distinguishable propagating excitations with canonical arrival measurements, after calibrated propagation phases. Write $x,y>0$ for angular frequencies, $E=x+y$ in inverse time units and $r=y/E$. Energy here is proportional to frequency by the same assumed action on each port. For a scale preserving response the wave in $dx\,dy$ is
$$
\psi(x,y)=f(E)g(r)/\sqrt E,\qquad \int |f|^2dE=1,\qquad \int_0^1 |g|^2dr=1 .
$$
This follows from the Jacobian $E$ and conservation plus covariance under **all** dilations on amplitudes. A branch of smaller weight contributes proportionately, provided other sectors fail both checks. Classical coherent joint amplitudes with the same squared readout obey the same mathematics. Two independent classical intensities with arbitrary random time tags need not do so.

Extend the wave by zero and Fourier transform with kernel $e^{-i(xt_x+yt_y)}/(2\pi)$. This defines a normalized time POVM by Plancherel. The phase equals $Ev+Eru$ for $u=t_y-t_x$ and $v=t_x$. Integrating over all $v$ removes interference between different totals. The delay density is
$$
p(u)=\int |f(E)|^2\,\frac{E}{2\pi}
\left|\int_0^1 g(r)e^{-iEru}dr\right|^2dE .
$$
The integral over $u$ is one. All products of frequency and time are dimensionless. The total frequency and the time difference are compatible in this sense. A single shot of the timing measurement need not reveal the total.

Set the time half-width to one. At fixed total the pass operator has kernel $\sin(Ed)/(\pi d)$ for $d=r-r'$, with continuous diagonal. Uniformly averaging over $E=b(1+\epsilon)$, $|\epsilon|\le 0.001$, gives the compact positive contraction
$$
K_b(r,r')=\frac{\sin(bd)}{\pi d}\frac{\sin(0.001bd)}{0.001bd}.
$$
For a different half-width multiply $b$ by that width. Write $P$ for multiplication by the indicator of the target interval. The two probabilities are $\langle P\rangle$ and $\langle K_b\rangle$ on separate trials. No joint success probability is assumed.

## A strict gap

Let $\lambda(K)=\sup_{\|g\|=1}\langle g,(P+K)g\rangle$. With $\bar K=(K_2+K_{14})/2$ the common optimum is $U=\lambda(\bar K)/2$. Separate constant shapes within the disjoint bands reach $L=(\lambda(K_2)+\lambda(K_{14}))/4$. One energy-conserving transformation can do this by choosing different unit vectors in the two bands and extending each isometry to a unitary on the total-frequency fiber. This breaks dilation covariance. It makes no claim about a passive or causal implementation. Allowing further changes within either band could do better. Mixtures cannot improve either optimum, by linearity. A fixed auxiliary multiplicity also drops out when both effects are tensored with its identity.

For any proper subinterval of positive length and any two distinct positive centers with common relative spread, **$U<L$** for these two optimization problems. Each top value exceeds one by testing a nonzero wave supported inside $P$. Its Fourier transform is entire and cannot vanish on a whole frequency interval. Compact perturbation leaves the essential spectrum of $P$ unchanged, so the top is attained. If equality held the common optimizer would optimize both individual terms. For $b_2>b_1$, the expectation of $K_{b_2}-K_{b_1}$ is strictly positive on each nonzero wave. At each relative offset the larger Fourier interval adds a positive integral by the same analyticity argument. Subtracting the eigenvalue equations now expresses $g$ as a nonzero scalar multiple of $(K_{b_2}-K_{b_1})g$, analytic on the interval. The first equation then makes $Pg$ analytic too. Since $Pg$ vanishes off the target it vanishes everywhere. Thus $g$ vanishes on the target, forcing $g=0$, a contradiction. The separate strategy needs distinguishable bands or an external setting label.

A conventional [Landau–Pollak bound](pairtime-protocol.md) gives $(1+\sqrt{\|P\bar K P\|})/2$ for the shared score. With strict support in the target, the best mean timing success is $\|P\bar K P\|$, bounded by the trace $0.1(2+14)/(2\pi)$. Dropping both positive-frequency edges would allow the entire real line in $r$. For a single sharp total the two effects there are projections and the Landau–Pollak value is attainable by adding the corresponding principal vectors. The optimization above retains those edges and the finite bands. Rescaling the fast timing window by $1/7$ makes the two kernels identical. Equal share intensities by themselves allow different phases and do not imply the common operator optimization.

## Reproducible bounds on the continuum

[The certificate](pairtime_bounds.py) uses rational arithmetic. Only the candidate decimals are suggested by a grid. Replace $\sin(Ed)/(\pi d)$ by its Taylor polynomial through $d^{60}$, averaging powers of $E$ exactly. Machin's identity with successive alternating bounds brackets $\pi$ between $p=3.141592653589793$ and $p+10^{-15}$. Taylor through sine degree 62 gives a uniform kernel error at most
$$
14.014^{63}/(3\cdot63!)+14.014\,10^{-15}/9<10^{-10}.
$$
The interval has length one so this controls operator norm as well. Write the resulting operator as $FCF^\ast$, with $F$ synthesizing powers of $z=2r-1$ up to 60 and $C$ the real symmetric coefficient matrix. Retain $P$ exactly.

At a trial $\ell>1$, conjugate $\ell-P-FCF^\ast$ by $(\ell-P)^{-1/2}$. On the complement of the range of $A=(\ell-P)^{-1/2}F$ the result is identity. Its quadratic form on $Av$ is $v^\ast(B-BCB)v$ for $B=A^\ast A$, an invertible rational moment matrix. A negative direction places the polynomial maximum above $\ell$. Positive definiteness places it below.

Multiply this last matrix by the positive common denominator $d_B^2d_C$. At each positive pivot form the symmetric Schur complement, flooring every product divided by the pivot before subtraction. The induced error has norm at most 61 by the absolute row sums. Subtract 61 times identity to continue with a lower bound when certifying positivity. Add it to use an upper bound when seeking a negative direction. Positive pivots to the end in the first case, or a negative pivot in the second, propagate the desired statement backwards by completing squares. No floating-point eigenvectors enter the certificates. Finally widen both ends by $10^{-10}$.

The [resulting brackets](pairtime-bounds.csv) imply $U\le0.66858940005$ and $L\ge0.68824009995$. Their difference exceeds 0.01965. These certify mathematical optima. Physical preparation error has to be bounded separately.
