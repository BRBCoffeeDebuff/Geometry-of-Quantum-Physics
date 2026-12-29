# 40C · One simultaneous interaction under a blank constraint

[Reader](adjust.md) · [Comparison](adjust-protocol.md) · [Numerics](adjust-check.md)

## 1. A norm budget for every bank

Use the signed frequency $x$, weight $w(x)$ and purification of the yes records from [40A §1](budgetline-proof.md#1-a-bound-on-every-local-operation). For one photon launch let $J$ be the joint probability of a signal and global vacuum. The signal probability on a blank must be at most $d$. Let $J_{\rm push}(d)$ be the supremum for a single coupling $\exp[-i\sum P_j X_j]$ with commuting conserved probe momenta, any finite bank of real local field weights, any private initial apparatus and any final effect on the apparatus. All additions to the wave are in this one coupling. There is no second interaction conditioned on a reading. Known phases on the probe side are allowed.

Compress the yes records in the direction of their vacuum transition as before. The contraction $M$ satisfies $J=|\langle\Omega,M\Psi\rangle|^2$, $\|M\Omega\|^2\le d$. The [40B variation argument](drive-proof.md#1-what-the-linear-dynamics-permits) applies on an arbitrary real space of displacements, giving $M=\int D(z)d\mu(z)$ with $\|\mu\|_{\rm TV}\le1$. Thus $\phi=P_1M^\dagger\Omega$, with $P_1$ the physical one-particle projection, satisfies
$$
\|\phi\|\le \int \|z\|e^{-\|z\|^2/2}\,d|\mu|(z)\le e^{-1/2}.
$$
This extends the coherent-state overlap bound to every probe bank of this form. The [40A weighted bound](budgetline-proof.md) remains $\int e^{-x}|\phi(x)|^2dx\le d$ by locality. Hence, with
$$
U(t)=\inf_{\lambda\ge0}(1+\lambda t)\int_{\mathbb R}
\frac{w(x)}{1+\lambda e^{-x}}dx,
$$
weighted Cauchy–Schwarz gives
$$
\boxed{\displaystyle J_{\rm push}(d)\le e^{-1} U(ed).}
$$
Indeed the first factor before minimization is $1/e+\lambda d$. This argument retains the strength of the blank constraint. Simply multiplying $U(d)$ by $1/e$ would be unjustified. At $d=10^{-4}$ the latter expression is about 0.07900, already disproved by the finite annulus example. At zero drive all joint probabilities are zero. At $d=0$ local vacuum separation forces zero signal. For $ed\ge1$ the bound reduces to the coherent ceiling. A complete optical mode needs access outside the window, so it has only the latter restriction under the same displacement coupling.

## 2. A constant loss can vanish from the leading coefficient

Let $C=1/(256\pi^6)$ and $L=\log(1/d)$. The unrestricted upper bound obeys $U(d)\sim Cd L^8$ by [40A §§2–3](budgetline-proof.md). The new upper bound behaves as $Cd(L-1)^8$. That is an equivalent, with no assertion here about a subleading coefficient.

To match it, keep a smooth exponent $0<a<1$. Fix any nonzero efficiency $\eta$ of an **exact scaled** one-to-zero operation available in 40B. Two examples are $\eta=1/(2\pi)$ and $\eta=1/8$. Choose the 40A wave weights at raw blank budget $t=d/\eta$ for sufficiently small $d$. Their ideal blank rate is $\rho(1-\rho)\le t$ after balancing. The exact readout therefore has actual blank probability at most $d$. Its joint rate is asymptotic to
$$
\eta C t[\log(1/t)]^8=C d[L+\log\eta]^8\sim C d L^8 .
$$
This establishes
$$
\boxed{\displaystyle J_{\rm push}(d)\sim J_{\rm interval}(d)\sim C d[\log(1/d)]^8 .}
$$
The construction uses finite derivative energy for each member. The proof needs only **two** probes and, for $\eta=1/8$, their usual Gaussian preparation and first-excitation joint projection. It does not require ideal sharp radii. The physical energy emitted by these fixed-strength probes still grows as a constant times $L$ by the [40A frequency price](budgetline-cost.md) and [40B line balance](drive-check.md). This is an unconditional mean, so the energy cost per joint success diverges even faster.

The leading proof is specific to the slow change of the logarithmic factor of this spectrum. If an ideal rate instead scaled as $d^\alpha$ with $0<\alpha<1$, exactly this substitution would leave a factor $\eta^{1-\alpha}$. Neither claim about asymptotic ratios guarantees a good finite operating point. Both comparisons hold the incident state and gate fixed, and permit the apparatus to change with the budget.

## 3. What was assumed?

A general interval instrument need not act by a coherent linear combination of displacements of variation at most one. In particular an ideal oscillator projection and reset can exceed the finite bound. Conversely a coherent selection of the probes is itself a quantum measurement with an assumed probability law. This argument derives the transfer **amplitude** and an efficiency penalty of a restricted interaction, conditional on that law. The independently paid work, an irreversible record and a value of the action unit have not been derived.
