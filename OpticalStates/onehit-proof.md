# 38T · A conditional one-step limit on the full rotor

[Physical picture](onehit.md) · [Screen](onehit-protocol.md) · [Numerical checks](onehit-check.md)

## Statement

Use the [units and energy balance of 38S](moving-proof.md). The optical mode has number $n\in\mathbb N_0$ and a free energy proportional to $n$. Remove this known rotation. Let $P=-i\partial_\theta$ with periodic boundary conditions, $S=e^{i\theta}$ and initial rotor momentum zero. In units of $E_0=\hbar^2/(2I)$ apply
$$
H_n(t)=P^2-2ng\cos(\theta-t+\phi_j),\quad
(j-1)\tau<t<j\tau,\quad \tau=\pi/(Mg),\quad 1\le j\le d=M-1 .
$$
$M\ge2$ is even. Time is measured in $\hbar/E_0$. Turn the coupling off outside the sequence. A free optical energy per excitation exceeding $2gE_0$ suffices for a lower bound on the joint energy. Neither the phases nor the times depend on the unknown $n$.

There are phases such that for $r(n)=0$ on multiples of $M$ and $1$ otherwise,
$$
\Pr(P\ne r(n)\mid n)\le \min\{1,4d^2(ng)^2[1+(\pi n/M)^2]\}.
$$
The actual output is the signed momentum, including negative and larger values. For $M\to\infty$ with $gM^2\to0$ the step succeeds uniformly on $1\le n<M$. Vacuum is exact. At $n=M$ the rotor approaches rest. Hence this sequence fails to converge uniformly over all numbers. On every **fixed** optical state its one-step probability tends to the nonvacuum weight. With finite mean number its mean kinetic gain in the chosen units tends to the same weight. No resetting inside a trial and only one final reading are required. The duration diverges.

## The elementary construction

In the exact rotating frame $\psi=e^{-itP}\varphi$ the generator in piece $j$ is
$$
H_j=D-\lambda(e^{i\phi_j}S+e^{-i\phi_j}S^\dagger),\qquad
D=P(P-1),\qquad\lambda=ng .
$$
On $R=\mathrm{span}\{|0\rangle,|1\rangle\}$ the projected motion for one interval is
$$
A_\phi=\begin{pmatrix}
x&i y e^{-i\phi}\\ i y e^{i\phi}&x
\end{pmatrix},\qquad a=\pi n/M,\quad x=\cos a,\quad y=\sin a.
$$
Here $R$ also denotes the projection and $Q=I-R$. The letter $P$ always denotes momentum.

This part implements a [known modular measurement by equatorial rotations](onehit-protocol.md). Take the desired rest amplitude
$$
p(x)=\frac{U_d(x)}{M}
=\frac{\sin(Ma)}{M\sin a}=\frac1M\sum_{\ell=0}^{M-1} e^{i(2\ell-d)a}.
$$
Use the continuous value at multiples of $\pi$. This finite sum has modulus one there and vanishes at all other sampled inputs. To see explicitly that phases exist, form the polynomial
$$
F(X)=\frac{1-p(\sqrt X)^2}{1-X}.
$$
The numerator is polynomial since $d$ is odd, and vanishes at 1. For $X<0$ the value of $p$ is imaginary. For $0\le X<1$ the phase average has modulus strictly below one. For $X>1$ use $x=\cosh t$ and the average of paired hyperbolic cosines, strictly above one. At 1 the limit is $(M^2-1)/3>0$ by expansion. Thus $F$ has no real zero. It has even degree $d-1$ and positive leading coefficient. Take a polynomial $b$ with its upper-half-plane roots including multiplicities and the square root of its leading coefficient. Then $q(x)=b(x^2)$ has degree $d-1$ and
$$
|p(x)|^2+(1-x^2)|q(x)|^2=1
$$
for real $x$. This includes the constant case $M=2$.

Peel the last rotation off the column $(p,i y q)^t$. At current degree $l>0$, let $u=q_{l-1}/p_l$ denote the ratio of leading coefficients. The leading identity gives $|u|=1$. Multiplication by $A_{\arg u}^\dagger$ replaces the polynomials by
$$
p'=xp+(1-x^2)\bar u q,\qquad q'=xq-u p .
$$
The two highest terms cancel and parity bounds the degrees by $l-1,l-2$. They must attain these bounds for $l>1$, by the same norm identity and recovery of degree $l$ by the forward rotation. At $l=1$ the new $q$ vanishes. Since $p(1)=1$ throughout, the final constant is 1. Use angles in reverse peeling order. For $M=4$ they can be chosen $(0,-\pi/2,0)$, giving $p=x(2x^2-1)$. At $n=4$ every segment is $-I$ on $R$ for any phase.

## Why it survives on all momenta

For any unit vector $z$ in $R$, let $w(t)=e^{-itH_j}z$ during one segment. Conservation of $\|H_j w\|$ and the perturbation norm yield $\|D w\|\le4\lambda$. Since $D\ge2Q$ on the ladder, $\|Qw\|\le2\lambda$. The two outward links are disjoint, so $\|RH_j Q\|=\lambda$. The projected equation and variation of constants give
$$
\|Rw(\tau)-A_{\phi_j}z\|\le 2\lambda^2\tau.
$$
These two errors are orthogonal. Subtract the two products of propagators by telescoping, taking exact factors **after** each difference and ideal factors **before** it. Every difference acts on a unit vector in $R$, without assuming the actual rotor returns to $R$ between pulses. The state error is at most $2d\lambda\sqrt{1+(\lambda\tau)^2}$. Squaring bounds probability outside the ideal target. The lab phase $e^{-iTP}$ leaves momentum probabilities unchanged.

Norm closeness alone does not control kinetic energy. On an arbitrary incoming state in the domain, each segment increases $\|D\varphi\|$ by at most $4\lambda$, by the same two triangle inequalities. Consequently
$$
0\le\langle D\rangle\le\|Q\varphi\|\|D\varphi\|\le8d^2\lambda^2 .
$$
Outside $R$, $|k|, k^2\le2k(k-1)$, so both kinetic and signed means differ from the probability of $+1$ by at most $16d^2\lambda^2$. Instantaneous phase changes leave the state continuous. The bounded nearest-neighbor perturbations preserve the common generator domain.

## What converges and who pays

The optical number is conserved. Tracing the light therefore weights each number-sector probability by the initial number distribution, even for coherent superpositions. Dominated convergence gives the asserted probability limit without a moment restriction. For an a priori mean bound $\mu$ the probability error is at most $4d^2(Mg)^2(1+\pi^2)+\mu/M$ by splitting off the high-number tail.

The actuator's work equals final rotor kinetic energy $K_n$ including jumps. By [38S](moving-proof.md),
$$
0\le K_n\le n(2gT+4gd),\qquad T=d\pi/(Mg).
$$
The moving field contributes at most $2gT$ per input unit. Switching on and off costs at most $4g$ combined, and each internal change at most $4g$. Thus the bracket stays bounded along the sequence. It gives an integrable majorant at finite mean number, proving convergence of the mean. The signed mean follows from $|\langle P\rangle|\le \sqrt{K_n}$. For $g=M^{-3}$ the duration grows as $\pi M^3$. The work bound does not cover cooling, an actuator's losses, reading the result or reset. Ideal jumps allow unlimited peak power. At finite $M$, a rounded potential with integrated supremum error $\epsilon$ per unit changes the state by at most $n\epsilon$. There is no fixed tolerance for arbitrary inputs.

A probability limit alone does not specify the outgoing field. For $M=4$, the ideal amplitudes of momentum one for inputs 1 and 2 are $e^{i\pi/4}$ and $1$ before the common lab phase. On a balanced superposition of those two numbers a hit therefore changes the relative phase. An uncorrected projection preserving the incident superposition would have unit squared overlap with it. Here the ideal squared overlap is $\cos^2(\pi/8)$. This is an example at fixed $M$, without a claim about limiting channel convergence. All results assume a quantum rotor, an imposed integer light coupling, and a final measurement. A classical field programmed with the same input and Schrödinger amplitudes can reproduce the calculated mode intensities. A rule for individual records still has to be supplied.
