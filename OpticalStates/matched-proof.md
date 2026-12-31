# 39T · A shape theorem for the source and the meter

[Reader](matched.md) · [Prior results](matched-protocol.md) · [Joint budget screen](matched-joint.md) · [Numerical certificates](matched-bounds.md) · [Controls](matched-check.md)

## 1. Which quantity is optimized?

Time is in pulse durations $\tau$, energy in $\hbar/\tau$. On $I=(0,1)$ let $f$ be real with $\int f=0$ and $\|f\|_2=1$. The known coherent field is $t\sqrt B f$ for an unknown signed real amplitude $t$. The energy at $|t|=1$ is $B$. Use the [39R bank of probes](effort-proof.md) with fixed couplings, commuting conserved momenta, possible entangled preparation, no feedback and no access to the outgoing field. The gate is exactly $I$. Allow at most mean added line energy $E$ on a blank. For $B,E>0$ let $\gamma_E$ be the maximum Fisher information divided by $4B$ over the source, coupling and final measurement. This is a precision criterion. Its conversion to a five-bit decision is a separate argument.

For a real weight $h\in H^1_0(I)$ extend by zero to the line. In the unitary Fourier convention put
$$
V(h)=\int_{\mathbb R}|\omega||\widehat h(\omega)|^2\,d\omega,\quad
D(h)=\int_I |h'|^2,\quad P h=h-\int_I h,\quad \lambda=1/(4E).
$$
$P$ acts inside the interval. The [39R proof](effort-proof.md) uses only the load $\langle f,h\rangle$ of the incident field. Substituting the actual energy gives the maximum divided by $4B$ for that shape as $\sup_h\langle f,h\rangle^2/(V+\lambda D)$. The attaining pointer position has mean $2t\sqrt B\langle f,h\rangle$ and variance $V+\lambda D$. A classical Gaussian reading with this mean and covariance has exactly the same Fisher information. Cauchy–Schwarz optimizes the source.
$$
\gamma_E=\sup_{h\ne0}\frac{\|Ph\|^2}{V(h)+\lambda D(h)},\qquad
f=\pm Ph/\|Ph\|.
$$
Existence follows by bounding $V+\lambda D$ by one and using weak compactness in $H^1_0$ and strong compactness into $L^2$. At zero $B$ or zero $E$ there is no reading of the parameter. Omitting the zero-area condition would remove $P$, but a nonzero area has divergent coherent action in this full-line massless field. An infrared cutoff or a balancing return changes the preparation.

## 2. Why the optimum has equal and opposite halves

All forms split under reflection about $s=1/2$. For every weight $D\ge4\pi^2\|Ph\|^2$ by the periodic Wirtinger inequality, since the endpoint values agree. To compare the other term, put $s=(1+\cos\theta)/2$ and expand $h=\sum_{j\ge1}a_j\sin(j\theta)$. The [interval Green expansion](gatecost-proof.md#2-solve-the-exact-gate) gives $V=(\pi/2)\sum j a_j^2$. Equivalently the harmonic filling maps conformally to a half strip with zero side values, where the modes decay as $e^{-jy}$. For the boundary norm and mean,
$$
\|h\|^2=\tfrac12\int_0^\pi h^2\sin\theta\,d\theta\le\tfrac\pi4\sum a_j^2,
\qquad \int_I h=\pi a_1/4.
$$
An even weight has only odd indices. After subtracting the mean, the coefficient of $a_1^2$ inside the upper bound is reduced from 1 to $1-\pi/4<1/3$. All remaining indices are at least 3. Consequently $V\ge6\|Ph\|^2$ on the even part.

The odd trial $h=\sqrt2\sin(2\pi s)$ has unit norm, $D=4\pi^2$ and $V=4\operatorname{Si}(2\pi)<5.68$. For example, use $V=\langle h',Hh'\rangle$ with $H(x,y)=-\log|x-y|/\pi$. Writing $k=2\pi$, the autocorrelation of $h'$ at lag $u\in[0,1]$ is $k^2[(1-u)\cos(ku)-\sin(ku)/k]$. Integrate the logarithm by parts using the primitive $k(1-u)\sin(ku)$. The bound follows from the alternating sine integral series $\sum_{r\ge0}(-1)^rk^{2r+1}/[(2r+1)(2r+1)!]$ through $r=14$ with decreasing tail. Thus every optimum is odd. Now $Ph=h$ and the source is proportional to the **actual measuring weight**. On this odd subspace the angular indices are even, giving $V\ge4\|h\|^2$, or $V\ge8\|h\|^2$ on the additional restriction $a_2=0$.

The optimal shape is unique up to sign after normalization. For an odd function replace its right half by its absolute value and extend oddly. The local derivative norm is unchanged. In the full-line difference integral for $V$, two points at positive distances $u,v$ from the midpoint have terms proportional to
$$
\frac{(h_u-h_v)^2}{(u-v)^2}+\frac{(h_u+h_v)^2}{(u+v)^2}.
$$
The difference kernel is stronger than the sum kernel. Taking absolute values strictly lowers the energy if both signs occur on sets of positive measure in that half. Exterior terms stay unchanged. Two orthogonal minimizers could then be chosen nonnegative on the right. They would have disjoint supports there, and their difference would be a sign-changing minimizer, a contradiction.

At infinite meter budget the same comparison holds in the completion for $V$ by density. The angular estimate gives compactness in $L^2$ by cutting off high indices. The resulting odd solution is the first antisymmetric eigenfunction of the exterior Dirichlet half-Laplacian. At the other limit $\gamma_E\sim E/\pi^2$ by the sine trial and Wirtinger. No fixed shape is exactly optimal at two distinct finite energies. Subtract the two normalized weak eigenvalue equations $(|D_s|-\lambda\partial_s^2)h=\gamma_E^{-1}h$ on $I$. An odd common solution must be a Dirichlet sine mode. The Hilbert transform of its truncated derivative has a logarithmic endpoint singularity because the slope is nonzero there. It cannot be proportional to the bounded sine mode.

## 3. Why the free action selects a different pulse

With all of the optical mode available, the Fisher information divided by $4B$ is the squared coherent norm $\mathcal A(f)=\langle f,H f\rangle$ by the [free-field convention](ending-proof.md). A maximizing shape exists by compactness of the log kernel. The cosine expansion of $-\log|\cos\theta-\cos\phi|$ gives
$$
\mathcal A(f)=\frac2\pi\sum_{j\ge1}\frac{b_j^2}{j},\qquad b_j=\int_I f(s)\cos(j\theta(s))\,ds .
$$
The constant vanishes by the zero-area constraint. By Parseval on $f(s(\theta))\sin\theta$ we have $\sum b_j^2\le\pi/4$. An even source has only even indices. Since $\cos(2\theta)=2(2s-1)^2-1$ has variance $16/45$ under uniform $s$, its inner product squared with the source is at most $16/45$. Therefore
$$
\mathcal A(f_{\rm even})\le1/8+8/(45\pi)<3/(4\pi)=\mathcal A(\sqrt3(2s-1)).
$$
The maximizing shape is odd. On the right half $H$ acts on odd fields by the strictly positive kernel $\pi^{-1}\log((u+v)/|u-v|)$ in distances from the midpoint. The same sign and orthogonality argument gives uniqueness and a definite sign on this half. The integral is continuous up to the endpoint by continuity of translations of the truncated log in $L^2$. Evaluated at the right endpoint on a nonnegative nonzero eigenfunction it is strictly positive. Thus this source has a continuous representative **nonzero at the end**. Every finite-energy optimum in §2 vanishes there. Even an ideal timed optimum has finite $V$, which forbids a continuous nonzero value at that edge by the divergent exterior term $\int h(s)^2/(1-s)\,ds$. No common optimizing shape exists.

For an explicit reversal compare $r=\sqrt3(2s-1)$ and $c=\sqrt{210}s(1-s)(2s-1)$. Exact polynomial integration gives
$$
\mathcal A(r)=3/(4\pi)>35/(48\pi)=\mathcal A(c),\quad V(c)=35/(2\pi),\quad D(c)=42 .
$$
The ideal gate for the ramp has only the $j=2$ term in the [sine Green series](gatecost-proof.md#2-solve-the-exact-gate), with coefficient $\sqrt3\pi/8$. Its maximum is $3\pi/64$. At $E=10.5$ the cubic read with itself reaches $1/(35/(2\pi)+1)>3\pi/64$. This comparison is exact, independent of numerical eigenvectors.

## 4. One curve and one budget

For any desired effective strength $S>0$ (Fisher information $4S$), the minimum of full-strength incident energy plus blank radiation is
$$
\boxed{\ \inf_{\substack{h\in H^1_0(I),\ h\ \mathrm{odd\ about}\ 1/2\\ \|h\|_2=1}}
\left[S V(h)+\sqrt{S D(h)}\right].\ }
$$
For fixed $E$ use §2, then minimize $E+S V+SD/(4E)$ in $E$. Equality requires $E=\sqrt{SD}/2$ and $B=SV+E$. Compactness gives a minimum as in §1. The formula holds even though the two costs are measured in different runs. It prices the two contributions specified in the protocol. A free meter would lead to the ideal gate limit as $E$ grows. Free incoming brightness would permit arbitrarily small positive $E$ with an unbounded source.

Here $V$ is exactly the least integrated squared gradient on an upper half-plane with trace $h$ on the time boundary, by extending each Fourier component with $e^{-|\omega|y}$. $D$ uses only the slope on the edge. The resulting one-curve minimum is the useful geometric reduction. The factor $1/4$ in the noise cost came from a quantum uncertainty relation. The sheet does not determine that relation, the phase reference, the dimensional action scale or which record actually appears.
