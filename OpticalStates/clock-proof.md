# 36H · A mixer and one nonuniform change of time

[Start with the picture](clock.md) · [Attribution](clock-protocol.md) · [Numerics and calibration](clock-check.md)

## Conditional statement

Let $V=C^\infty(S^1,\mathbb R)/\mathbb R$ with the smooth quotient topology. Phase $t$ runs through $2\pi$ over one physical period $\tau$. The power-normalized carrier in physical seconds $u$ is $v(u)=d f(2\pi u/\tau)/du$. Thus $\int v\,du=0$ per period and $f$ has units of the square root of action. Write $f_k$ for the coefficient with basis $e^{ikt}$ and normalized integral. Define

$$
\mathcal A(f)=2\pi\sum_{k\ne0}|k|\,|f_k|^2.
$$

Take a nonconstant continuous binary match probability $P(x,y)$ on $V^2$, with $P(x,x)=1$. Write $p(A)=P(x,y)$ for $A=(x,y)$. Assume

1. Independent comparisons and invariance of their joint pass probability under balanced mixing of both preparations and both tests, so for every $A,B$ in $V^2$,
   $$p(A)p(B)=p((A+B)/\sqrt2)p((A-B)/\sqrt2).$$
2. Common shifts of the time origin preserve $P$. So does applying $R f=f\circ h_b$ to both entries for **one** fixed $0<b<1$, where
   $$e^{ih_b(t)}=M_b(e^{it}),\qquad M_b(z)=\frac{z-b}{1-bz}.$$

Then for a single $a>0$ with units of action,

$$
P(x,y)=\exp[-\mathcal A(x-y)/a].
$$

Conversely this probability satisfies the assumptions. These are operational equalities for every input. Equal splitting of just one signal against a blank is a weaker test. No Gram representation or choice of quadrature orientation is assumed. Nonconstant response and exact self-matches exclude respectively the trivial rule and uncorrected false counts.

## Why the difference is forced

Put $B=0$. Since $p(0)=1$, $p(A)=p(A/\sqrt2)^2$. Iteration and continuity at zero rule out a zero probability. Putting $A=0$ also gives evenness. Taking $Q=-\log p$ and applying the scaling law yields

$$
Q(A+B)+Q(A-B)=2Q(A)+2Q(B).
$$

By the parallelogram argument $H(A,B)=[Q(A+B)-Q(A-B)]/4$ is a symmetric bilinear form. Indeed expanding with the last identity gives $H(A+C,B)+H(A-C,B)=2H(A,B)$. The continuous midpoint equation and $H(0,B)=0$ give linearity, then use symmetry. Also $H(A,A)=Q(A)\ge0$. Every $(y,y)$ has zero norm and hence zero pairing with every vector by positivity of the quadratic along each real line. Subtraction gives $Q(x,y)=Q(x-y,0)=q(x-y)$. Common displacements and exchange symmetry now follow.

## One coefficient at each frequency

Write $B_q$ for the polarization of $q$. Averaging the simultaneous shifts of each pair of sines and cosines over $2\pi$ shows that different frequencies are orthogonal, with equal sine and cosine weights $w_n$ at a given $n>0$ and zero mixed pairing. Smooth Fourier convergence and continuity leave no further terms. Put $c_n(t)=\cos nt$ in fixed amplitude units. Since $R$ is invertible,

$$
B_q(Rc_1,c_n)=B_q(c_1,R^{-1}c_n).
$$

The coefficient of $c_n$ in the first transformed function is $(1-b^2)b^{n-1}$ by expanding $M_b=-b+(1-b^2)\sum_{n\ge1} b^{n-1} z^n$. The coefficient of $c_1$ in the second is the first derivative of $M_{-b}(z)^n$ at zero, namely $n(1-b^2)b^{n-1}$. Both expansions are real parts of analytic series. The constant drops out. Thus $w_n=nw_1$, with $w_1>0$ by nontriviality. Equivalently $q(f)=2w_1\sum |k||f_k|^2$ in these units. A cosine of physical primitive amplitude $F$ has action $\pi F^2$, so its exponent $w_1$ fixes $a=\pi F^2/w_1$.

Conversely each mode on a half-cylinder has minimizing continuation $f_k e^{ikt-|k|y}$ for the integral of the squared gradient, giving $\mathcal A$ by [completion of the square](../ActionScale/boundary-proof.md). In disk coordinates $z=e^{-y+it}$ this is the regular harmonic filling. A conformal change scales a squared gradient by the area Jacobian, preserving the integral. Composition with $M_b$ takes fillings bijectively into fillings for the transformed boundary. This proves invariance of the minimum. The quadratic parallelogram identity verifies the mixer. The weight is also energy per angular frequency by Parseval applied to $v$.

This is a real coefficient proof of a special case of established Dirichlet uniqueness. See [Arazy and Fisher, Theorem 1 and related work](clock-protocol.md). The mixer supplies a route to the quadratic premise.

## How far can the symmetry go?

Normalize $w_1=1$. For any smooth orientation-preserving circle diffeomorphism take $g(t)=e^{ih(t)}$. Its winding number is one, so

$$
1=\frac{1}{2\pi i}\int_0^{2\pi}\bar g\,g'\,dt=\sum_k k|g_k|^2,\qquad
\frac{q(\cos h)+q(\sin h)}2=\sum_k |k||g_k|^2=1+2\sum_{k<0}|k||g_k|^2 .
$$

Equality to one requires all negative frequencies to vanish. The resulting analytic extension is continuous on the closed disk with unimodular boundary, hence has no zeros near the boundary. By the argument principle it has one simple zero. Divide out the corresponding Blaschke factor $(z-z_0)/(1-\bar z_0 z)$. The maximum principle applied to the quotient and its inverse forces a constant phase. Conversely all these disk maps work by the same area argument. The two fundamental comparisons together suffice for this exact classification. For orientation reversal one can also compose with reflection. The known degree identity and stronger stability literature are credited in the [screen](clock-protocol.md).

For $h=t+\epsilon\sin(2t)$, $|\epsilon|<1/2$, the map is increasing. Its Fourier coefficients at $1+2j$ are $J_j(\epsilon)$, so a negative component already appears at $-1$ for our nonzero small examples. Demanding invariance under all such changes forces the trivial match law.

## What was assumed about the apparatus?

The retimed primitive requires the **carrier** $h_b'(t)v(\tau h_b(t)/(2\pi))$ at $u=\tau t/(2\pi)$ with $h_b'=(1-b^2)/|1-b e^{it}|^2$. Merely composing a cosine carrier with $h_b$ gives mean $-b$ and leaves the allowed space. At fixed period the energy of a transformed fundamental relative to the original is

$$
\sum_{n\ge1}n^2(1-b^2)^2b^{2n-2}=\frac{1+b^2}{1-b^2}.
$$

A source or control must provide that work. A coordinate relabeling would change the measure and the physical clock as well.

Without a nonlinear clock symmetry the energy weight $n^2$ also works. Without the mixer the choice $P=\exp[-(\mathcal A/a)^2]$ works under the disk symmetry. With the mixer but without a joint test of the two arms, independence alone imposes no such equation. With a finite band the transformed fundamental already leaves the band. No finite experiment establishes the exact infinite-dimensional hypothesis.
