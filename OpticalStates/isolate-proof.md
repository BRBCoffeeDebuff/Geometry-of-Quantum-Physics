# 36Y · A stretch from smooth changes of clock and the shared quarter turn

[Plain explanation](isolate.md) · [Prior work and frozen test](isolate-protocol.md) · [Measurement](isolate-check.md)

## Statement

In the real Hilbert completion of smooth periodic primitives modulo constants use the squared norm

$$
\|f\|^2=\sum_{k\ne0}|k|\,|f_k|^2=\mathcal A(f)/(2\pi)
$$

from [36H](clock-proof.md). Fix an action unit. Phase $\theta$ is dimensionless and the control parameter $t$ measures the deformation, independent of physical duration. Put $c_n=\sqrt{2/n}\cos(n\theta)$ and $s_n=\sqrt{2/n}\sin(n\theta)$ for positive $n$. These are orthonormal. Define

$$
J c_n=s_n,\quad J s_n=-c_n,\qquad
C(t)f=f\circ h_t,\qquad
h_t(\theta)=\arg(\cos\theta+i e^{-2t}\sin\theta)
$$

with increasing degree-one lift. Both controls preserve $\int f\,dg/(2\pi)$ by the mode pairs and change of variables respectively. A physical implementation on the signed wave $df/du$ in seconds $u$ requires the derivative of the warped primitive, including the Jacobian. A relabeling of coordinates alone changes no observation.

Let $P$ act by $+1,-1$ on $c_1,s_1$ respectively and by zero elsewhere. For each fixed real $r$, with products acting from the right,

$$
E(t)=C(t/2)J C(-t)J^{-1} C(t/2),\qquad
\left\|E(r/N)^N-\exp(rP)\right\|_1=O_r(N^{-2}).
$$

Here the trace norm is the sum of singular values of the **difference of real waveform maps**. This implies uniform convergence on the unit ball of the action space, including inputs of arbitrarily high frequency. It does not imply uniform convergence over quantum states of unrestricted energy.

## Why clocks alone fail

Every finite composition of smooth orientation-preserving clock changes is one such change $h$. If the fundamental plane is preserved modulo constants, $e^{ih(\theta)}$ is a Laurent polynomial on frequencies $-1,0,1$. A constant-modulus finite polynomial of this kind has only one nonzero coefficient. Otherwise the highest nonzero frequency difference in its squared modulus comes from a unique nonzero product. Degree one forces a rotation. Even a strong limit of clocks on both inputs cannot give the desired nonzero stretch. The removed complex constants have modulus bounded by one. Take a convergent subsequence. The proposed limit plus that constant must have unit modulus almost everywhere by $L^2$ convergence. The coefficients at both signs would be nonzero for $r\ne0$, a contradiction.

## The two signs that matter

The flow law follows by multiplying the vertical coordinate by $e^{-2t}$ before normalizing. Its velocity is $-\sin(2h_t)$, with $e^{-2|t|}\le h_t'\le e^{2|t|}$. The generator on smooth functions is $A=-\sin(2\theta)\partial_\theta$. Product-to-sum identities give on either type $b=c,s$ for $n\ge2$

$$
A b_n=\tfrac12\sqrt{n(n-2)}\, b_{n-2}
-\tfrac12\sqrt{n(n+2)}\, b_{n+2}
$$

where the constant term is dropped. The exceptional case is

$$
A c_1=\tfrac12 c_1-\tfrac{\sqrt3}{2}c_3,\qquad
A s_1=-\tfrac12 s_1-\tfrac{\sqrt3}{2}s_3 .
$$

Every off-diagonal entry belongs to a skew pair, identical on both lists. Thus $A-JAJ^{-1}=P$. This is the harmonic-two instance of the [known Fourier sign selection rule](isolate-protocol.md). The averaging cancels the common ladder while adding the opposite diagonal entries.

For smooth $g=C(t)f$, differentiation gives $d\|g\|^2/dt=\langle g,Pg\rangle$. Smooth Fourier tails justify the rearrangement. Hence $\|C(t)\|\le e^{|t|/2}$ in both time directions. This gives a strongly continuous bounded-on-compact-intervals group by density. Use the smooth invariant domain for all generator products below.

## Uniform estimate without a mode cutoff

A Taylor series in $A$ in operator norm would be invalid. Instead set $K(t)=C(t)J C(-t)J^{-1}$. On smooth vectors differentiate the product,

$$
K'(t)=B(t)K(t),\qquad B(v)=C(v)P C(-v).
$$

For $j=0,1,2$ the commutators $P_j=\operatorname{ad}_A^j P$ are finite matrices with support through harmonic $1+2j$, where $P_0=P$. The derivatives $B^{(j)}(v)=C(v)P_j C(-v)$ exist in trace norm. Indeed each finite matrix is a sum of outer products of smooth vectors. Moving the right factor to the covector uses $A^*=P-A$ there, so these vectors lie in the required adjoint domains. Equivalently differentiate the smooth pairings and integrate twice, using strong continuity of the adjoint group on the Hilbert space and finite rank. Thus $\|B^{(j)}(v)\|_1\le e^{|v|}\|P_j\|_1$. The bounded integral evolution agrees with $K$ by uniqueness on smooth inputs and density.

Conjugating $K(t)$ by $C(-t/2)$ gives $E(t)$. It shifts the integration interval for $B$ to $[-t/2,t/2]$. Compare its ordered integral series to that for constant $P$. Write $d=|t|$, $M=e^{d/2}$ and $M_j=M\|P_j\|_1$.

* First integral. The linear term in $v$ integrates to zero, leaving trace error at most $M_2 d^3/24$.
* Second integral. In $B(v)B(w)-P^2$ replace each factor once. Since $\|B(v)-P\|_1\le M_1 d/2$ and $\|B\|\le M$, the ordered area gives at most $M M_1 d^3/2$.
* Terms of degree at least three. Use one trace factor and bound the others in operator norm. The two tails together cost at most $4e^{Md}(Md)^3/6$ since $\|P\|_1=2$. The same estimates apply to reversed orientation.

This proves local trace error $O_r(d^3)$ for $d\le |r|$. Both one-step norms are at most $e^d$, so telescoping $N$ steps costs at most $N e^{|r|}$ times the local error. Without centering, $K(t)$ has an uncancelled linear integrand over $[0,t]$, giving a global $O_r(1/N)$ bound. For $r=0$ both are exactly the identity. No smoothness of an input is required after extension.

## Which premise changed?

A delay $Df(\theta)=f(\theta-\pi/2)$ has $DAD^{-1}=-A$. Replacing $J$ with $D$ makes every cycle $C(2t)$, so all repetitions give one bare $C(2r)$. Omitting the turn gives identity. The turn of **every** positive frequency through the same angle is additional apparatus, even when the waveform space has a natural complex structure.

For $N$ cycles, adjacent half legs combine to give $2N+1$ clock legs, $2N$ quarter turns including inverses and total absolute clock strength $2|r|$. The flow is orientation preserving even on the reversed leg. Delay, bandwidth, memory, noise and work to implement these controls do not follow from this count. A cosine of unit action at gain 2 leaves with four units in the limit. An external device must account for the difference. A Gaussian quantum implementation of these symplectic maps is a possible comparator under [36I](emission-proof.md). The proof alone supplies no law for fluctuations, detector clicks or the transformation of an arbitrary unknown optical input.
