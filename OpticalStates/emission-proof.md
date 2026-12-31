# 36I · A sharp mean, a failed click inference and a repair

[Picture](emission.md) · [Attribution](emission-protocol.md) · [Tests](emission-check.md)

## Boundary kinematics

Work on the real periodic primitives of [36H](clock-proof.md), completed in the action norm and quotiented by constants. Adopt the bosonic model of a single traveling channel, one oscillator at each positive integer harmonic. Use $z_n=\sqrt{4\pi n/a}\, f_{-n}$, $n>0$, for the coherent amplitude so $\sum|z_n|^2=\mathcal A(f)/a$. The usual calibration is $a=\hbar$. The positive energy per quantum is $n\hbar\omega_1$ with $\omega_1=2\pi/\tau$. The choice of Fourier sign makes $J$ multiplication by $i$. Let $h$ be a smooth increasing degree-one circle diffeomorphism with derivative bounded away from zero.

Demand that on coherent inputs the **output mean amplitude** implements $f\mapsto f\circ h$. Write

$$
c_{kn}=\frac{1}{2\pi}\int_0^{2\pi} e^{inh(t)-ikt}\,dt,\quad
A_{mn}=\sqrt{m/n}\,\bar c_{m n},\qquad
B_{mn}=\sqrt{m/n}\,c_{-m,n}.
$$

The resulting first moment is $Sz=Az+B\bar z$, directly by taking the $-m$ Fourier coefficient for a real primitive. A constant component has no effect. The transformation preserves $\int f\,dg$ by change of variables, hence the canonical symplectic form proportional to $\operatorname{Im}\langle z,w\rangle$. Boundedness and bounded inverse follow from the circle half-derivative seminorm, proportional to the double integral of $|f(t)-f(u)|^2/|e^{it}-e^{iu}|^2$. To see the identity, use shifts to diagonalize and integrate the squared geometric sum for each harmonic. A smooth bi-Lipschitz change of variable distorts both measure and chord ratio by bounded factors.

The phase in $c_{-m,n}$ has derivative $nh'+m\ge c(n+m)$. Integrate by parts repeatedly with the large parameter $n+m$ and the normalized phase. Its derivatives are uniformly bounded, with first derivative bounded below. Periodicity cancels the endpoint terms. Thus $B_{mn}$ decays faster than every power of $m+n$, including the square root factor. In particular $B$ is trace class by absolute summability of its entries and has finite energy-weighted square sum. By [Shale's criterion](emission-protocol.md) there is an ideal unitary implementing $U^\dagger a_m U=\sum_n(A_{mn}a_n+B_{mn}a_n^\dagger)$. This is a statement about complete histories. A step-by-step causal apparatus, its latency and its pump are additional engineering requirements.

## A bound without assuming that operator identity

Take **any** deterministic normal quantum channel with a fixed Stinespring isometry $V$ including its environment. Write $\psi_0=V|0\rangle$, $\psi_n=V|1_n\rangle$, and let $a_m$ act at the output. Assume the prescribed first-order mean response at zero along each coherent mode and locally bounded output mean number in mode $m$ along that input. The latter holds for the ideal and randomized examples. Use units in which $[a_m,a_m^\dagger]=1$.

For one coherent coordinate $\lambda$ the isometric image is $\psi_0+\lambda\psi_n+O(|\lambda|^2)$ in norm. The coefficient of $\bar\lambda$ in the output mean of $a_m$ is

$$
B_{mn}=\langle\psi_n|a_m|\psi_0\rangle .
$$

For the unbounded observable, split the mean increment into the varying bra against $a_m V|\lambda\rangle$ and the fixed bra against the change in ket. The first output vector after annihilation converges weakly to $a_m\psi_0$ by local boundedness and testing against the dense adjoint domain. In the second term $a_m^\dagger\psi_0$ exists by finite vacuum number. This justifies the first derivatives. Equivalently, measure the matrix element itself with the finite probes below.

The $\psi_n$ are orthonormal. Bessel's inequality gives

$$
N_m(0)=\|a_m\psi_0\|^2\ \ge\ \sum_{n\in I}|B_{mn}|^2
$$

for any measured input subset $I$. This is the projection argument of [nonlinear amplifier noise theory](emission-protocol.md) in the present multimode coordinates. For all inputs the unitary above attains equality at every output since applying the transformed annihilator to vacuum leaves only one-photon terms. Thus the exact minimum mean number and excess energy in units of $\hbar\omega_1$ are respectively

$$
N_*=\sum_{mn}|B_{mn}|^2,\qquad E_*=\sum_{mn}m|B_{mn}|^2 .
$$

For the fundamental alone [the degree identity](clock-proof.md) gives

$$
\sum_m|B_{m1}|^2=\frac12\left[\frac{q(\cos h)+q(\sin h)}2-1\right]
$$

with unit fundamental weight. These $q$ values describe the **mean shapes**. For a noisy device its actual quantum pass probabilities need not equal the coherent-wave expressions. The minimum is zero exactly for a disk automorphism on the rim, since then every $e^{inh}$ has no negative coefficients. Any other clock enlarges at least one fundamental squared distance. A channel taking every coherent input to the corresponding pure retimed coherent state would decrease fidelity for that pair against vacuum, contrary to monotonicity. Supplying the input label to a separate source evades the premise.

## An independent local energy formula

For the ideal implementer use the current $j(t)=\sum_{n>0}\sqrt n(a_n e^{-int}+a_n^\dagger e^{int})$ up to an immaterial common quadrature convention. For the primitive used above the derivative actually replaces $a_n$ by $-i a_n$ in this formula. Use that derivative quadrature throughout, which has the same vacuum correlation and integrated energy. It transforms as $h'(t)j(h(t))$. Its vacuum two-point function away from coincidence is the Abel limit $\sum_{n>0}ne^{-in(t-u)}=-1/[4\sin^2((t-u)/2)]$. Subtract the original vacuum correlation before taking coincidence. Smoothness of the difference also follows from rapid decay of $B$ and polynomial Sobolev bounds on the smooth change of variable. Equivalently use real, symmetrized correlations. No imaginary contact term remains because the commutator is preserved.

The transformed minus original kernel at coincidence is
$$
-\frac16\{h,t\}+\frac{1-h'^2}{12},\qquad
\{h,t\}=\frac{h'''}{h'}-\frac32\left(\frac{h''}{h'}\right)^2 .
$$
Indeed $h'(t)h'(u)/(h(t)-h(u))^2$ has constant term $\{h,t\}/6$ after removing $(t-u)^{-2}$, and $1/(4\sin^2(x/2))=1/x^2+1/12+O(x^2)$. The mean of the normally ordered current square is twice the mode energy, as only opposite frequencies survive. Periodic integration of $(h''/h')'$ therefore gives

$$
E_*=\frac1{24}\left\langle (h''/h')^2+1-h'^2\right\rangle_t .
$$

This is the circle version of the stress transformation. For $h=t+\epsilon\sin 2t$, $|2\epsilon|<1$, averaging $1/(1+2\epsilon\cos 2t)$ gives $1/\sqrt{1-4\epsilon^2}$, so $24 E_*=4(1/\sqrt{1-4\epsilon^2}-1)-2\epsilon^2$. The energy diverges as the minimum rate approaches zero. No field energy comes from an unpowered relabeling of time.

## How often is the vacuum output nonempty?

For the **ideal unitary**, take the singular values $s_j$ of $B$. The symplectic map is a passive rotation, independent one-mode squeezes $z_j\mapsto d_j z_j+s_j\bar z_j$ with $d_j=\sqrt{1+s_j^2}$, and a passive rotation. To justify the infinite extension of [Bloch–Messiah reduction](emission-protocol.md), use the real polar decomposition $S=KP$. Both factors are symplectic since $J^{-1}S^*SJ=(S^*S)^{-1}$, with real adjoint here. Thus $K$ is complex unitary, and $P-P^{-1}=K^{-1}(S+JSJ)$ is compact by compactness of the antilinear part. It follows by functional calculus that $P-I$ is compact. Eigenvalues $e^{r_j}>1$ pair under $J$ with $e^{-r_j}$. Choose an orthonormal basis in each expanding subspace and include its $J$ partners. The rest is a complex identity block. This gives the squeeze form with $s_j=\sinh r_j$, which are precisely the antilinear singular values.

The one-mode squeezed vacuum has only even coefficients with successive ratio in magnitude $(s_j/d_j)\sqrt{(2k+1)/(2k+2)}$, from the annihilation equation for the inverse squeeze. The binomial series normalizes the vacuum probability to $1/d_j$. Hence
$$
P_{\rm lit}^{\rm ideal}=1-\exp\left[-\frac12\sum_j\log(1+s_j^2)\right].
$$
Passive rotations preserve total vacuum. The product converges since $\sum s_j^2<\infty$.

### Counterexample with exactly the same first moments

Suppose $L=\sum_j s_j>0$, finite as shown above. Choose any $0<p<1$. Keep the two passive rotations. Replace the middle layer by identity with probability $1-p$. Otherwise select just one active mode $j$ with unconditional probability $p_j=p s_j/L$ for each $s_j>0$. On that mode perform a heterodyne measurement with complex outcome $w$ and prepare a coherent state of amplitude

$$
u_j w+v_j\bar w,\qquad u_j=1+(d_j-1)/p_j,\qquad v_j=s_j/p_j .
$$

Leave all other modes alone. For coherent input $z_j$, $w$ has density $\pi^{-1}e^{-|w-z_j|^2}$. Thus $1-p_j+p_j u_j=d_j$ and $p_j v_j=s_j$. This trace-preserving mixture has the exact mean map on every coherent input, without any herald selection. Its vacuum output satisfies

$$
P_{\rm lit}=\sum_j p_j\left[1-\frac1{\sqrt{(1+(u_j+v_j)^2)(1+(u_j-v_j)^2)}}\right]\le p,\qquad
N(0)=\sum_j p_j(u_j^2+v_j^2)\ge L^2/p .
$$

The first expression integrates the coherent empty probability over two independent real Gaussian quadratures of variance $1/2$. For each fixed $p$, $u_j\le 1+L/p$ and $v_j=L/p$. The mean is finite and locally bounded. Even the vacuum energy is finite since the brightness weight in each output squeeze mode is bounded by a constant times $s_j$ and
$\sum_m m(\sqrt{BB^\dagger})_{mm}\le\sum_m m\sqrt{\sum_n|B_{mn}|^2}<\infty$.
Thus the infimum of the click probability is zero, unattained if $B\ne0$. Its approach here is costly. The cost inequality just given describes this construction.

### A finite repair

Let $P_m$ be the probability of any occupation in output mode $m$ on vacuum. Independently upper bound $H_{mn}=\|a_m\psi_n\|^2$ on a one-photon input. Since $a_m^\dagger\psi_n$ has at least one photon in $m$, Cauchy–Schwarz gives

$$
P_{\rm any}\ \ge\ P_m\ \ge\ \frac{|B_{mn}|^2}{1+H_{mn}} .
$$

The numerator can be measured without assuming an infinitesimal derivative. Feed $(|0\rangle+e^{i\phi}|1_n\rangle)/\sqrt2$ and record the complex mean $F_\phi$ of mode $m$. For the four quarter phases, $\tfrac12\sum_\phi e^{i\phi}F_\phi=B_{mn}$ by linearity of the channel. A lower bound on the absolute coefficient and an upper bound on the single-input mean suffice. Neither an unverified gain formula nor a small sample average on an unbounded distribution secures those bounds. See [calibration](emission-check.md).
