# 85E · Where the work went

[Index](README.md) · [Prior work and test design](forgottenwork-protocol.md) · [Program](forgottenwork.py) · [Data](forgottenwork-data.csv) · [Checks](forgottenwork-checks.csv) · [Replay](README.md#replay)

**Where did the work go?** One flip among 65,536 independent warm spins adds about .462 thermal energy units on average. A person who sees just the final detector can change the probability of an alarm by at most .00162 between blank and pulse. The background fluctuations of the total energy are large. Averaging many calibrated energy readings can still reveal the shift.

When we forget the contact address, the entropy of the mixture rises by almost .462 nats in this example. Keep an address register and the conditional entropy rise is zero. This is information accounting. A physical story for who forgets the address and how a permanent mark forms is still needed.

![One local flip and a rare global flip have equal mean work and vanishing contrast but different entropy limits](forgottenwork.png)

## An important trap

Here each two-level spin has gap $1/\beta=k_{\rm B}\Theta$ and excited probability $r=1/(1+e)$. Compare two launch rules.

* Flip one uniformly selected spin every time.
* With probability $1/n$ flip **all** $n$ spins. Otherwise do nothing.

Both have mean work $(1-2r)/\beta$. Both approach zero single-shot contrast. In the second case the contrast is at most $1/n$ and the entropy gain of mixing two unitarily related states is at most the binary entropy $h(1/n)$ by the entropy-of-mixing bound. Thus the relative entropy left in the second detector tends to $1-2r$ even as its best pulse alarm becomes useless. The permission to strike the whole array on a rare trial matters. A bound on mean work alone cannot replace a local input.

## Statement for bounded local pulses

Keep the finite spin assumptions, $\rho,Q,M$ and $\delta=\tfrac12\|Q-\rho\|_1$ of [85D](warmkick.md). Take natural logarithms. Write $\overline W=\operatorname{tr}H(Q-\rho)$ for average injected energy at fixed initial and final Hamiltonian. Then, as $M\to\infty$,

$$
 0\le D(Q\Vert\rho)=\beta\overline W-[S(Q)-S(\rho)]
 =O(\delta\log(1/\delta))\longrightarrow0.
$$

Use zero on the right when $\delta=0$. The equality follows by inserting $\log\rho=-\beta H-\log Z$. Each fixed pulse preserves entropy, so $S(Q)-S(\rho)$ is also the Holevo information between the classical contact index and the quantum array. It need not be attainable by a measurement. For a translation invariant system with translated copies of the same pulse, this proves the entropy limit in [Diósi's Eqs. (9)–(12)](forgottenwork-protocol.md) for the bounded spin lattice setting. It leaves unbounded continuum fields open. In an inhomogeneous array the difference goes to zero even when mean work has no separate limit.

## Proof of the missing uniform estimate

**Locality controls high energy transitions.** Let $H=\sum_X h_X$, $J=\sup_x\sum_{X\ni x}\|h_X\|$, and let $p$ bound both the number of sites per interaction and the support size of a pulse. If $J=0$ the claim is immediate. For the $l$th commutator with $H$ expand in ordered interactions. At step $j$ only terms meeting the union of at most $jp$ sites can contribute. Their total norm is at most $jpJ$ and each commutator costs a factor two. Thus

$$
 \|\operatorname{ad}_H^l(U_i)\|\le (2pJ)^l l!.
$$

Set $a=\min(1,1/(2\beta pJ))>0$. The series for $A_i=e^{a\beta H/2}U_i e^{-a\beta H/2}$ has norm bounded by the sum of a geometric series with ratio at most one half. Hence, for $Q_i=U_i\rho U_i^\dagger$,

$$
 \operatorname{tr} Q_i^{1+a}\rho^{-a}=\operatorname{tr}\rho A_i^\dagger A_i\le4,
 \qquad \operatorname{tr} Q^{1+a}\rho^{-a}\le4 .
$$

For the second inequality use operator convexity of $x^{1+a}$ for $0<a\le1$. For $a<1$ the integral representation is a positive multiple of $\int_0^\infty t^{a-1} x^2/(x+t)\,dt$. The integrand without the weight equals $x-t+t^2/(x+t)$, operator convex by convexity of inversion. At $a=1$ use the square directly. This step only needs a **short** imaginary time even for a cold array.

**Convert the bound to ordinary relative entropy.** For eigenpairs $(q_j,u_j)$ of $Q$ and $(r_k,v_k)$ of $\rho$, use the probability law $q_j|\langle u_j,v_k\rangle|^2$ and $Z'=\log(q_j/r_k)$. These are the [Nussbaum–Szkoła variables](forgottenwork-protocol.md), a proof device. By spectral expansion

$$
 E Z'=D(Q\Vert\rho),\quad E e^{-Z'}=1,\quad E e^{aZ'}\le4,
 \qquad E(1-e^{-Z'/2})^2=\|\sqrt Q-\sqrt\rho\|_2^2\le2\delta.
$$

For the last inequality put $A=\sqrt Q,B=\sqrt\rho,T=A-B$. Pair $A^2-B^2=AT+TB$ with $\operatorname{sign}T$ in the trace. This gives $\operatorname{tr}|T|(A+B)\ge\operatorname{tr}T^2$ by taking diagonal elements in the eigenbasis of $T$. The pairing is at most the trace norm of $Q-\rho$.

Set $f(z)=z-1+e^{-z}$ and $g(z)=(1-e^{-z/2})^2$. For $L\ge2$ we have
$f(z)\le3L g(z)+(z-L)_+$. Indeed both vanish at zero and $f'/g'=1+e^{z/2}$, so for $z\le2$ use $f\le(1+e)g$ by integration on each side of zero. Above two, $g>1/3$ and $f\le z$. Taking expectations and integrating the exponential tail gives

$$
 D(Q\Vert\rho)=E f(Z')\le 6L\delta+4e^{-aL}/a.
$$

Choose $L=\max(2,\log(1/\delta)/a)$ for positive $\delta$. Together with the trace bound this gives, for instance, $O(\log\log M/\log M)$ at large $M$. No small eigenvalue of the full thermal state appears. Constants deteriorate as absolute zero is approached.

## Reproduction and an energy measurement

Run **forgottenwork.py** per the index. No random seeds. [Direct matrix checks](forgottenwork-checks.csv) use a matrix exponential, matrix logarithms, spectra and independent multiplication of energy and state differences. Include nonuniform weights, one address, disordered fields and a tilted pulse. Tolerance $10^{-8}$. At seven sites with transverse field .7 and $\beta=.45$, $\beta\overline W=.725847$, entropy gain .469637, relative entropy .256211. The uniform analytic ceiling is loose, 16.20 there. At a known address the gain vanishes exactly. These are checks of the identities.

For the [independent array](forgottenwork-data.csv) the blank excitation count $k$ is binomial. The one-flip likelihood is $(k/n)e+(1-k/n)/e$. The rare all-flip count law mixes the original binomial with its reflection. Summing over counts is exact by permutation symmetry. At 65,536 sites the residual relative entropies are .00000829 and .461933 nats respectively. Logarithmic arithmetic avoids losing the rare high-energy sector.

For one preselected test take 256 independent spins and the one-flip law. Measure only final total excitation count in randomized independent pulse and blank samples. At fixed parameters both counts have variance $256r(1-r)$ since flipping one changes its bias to $1-r$ and every address gives the same sum law. For 100,000 independent pairs the mean count difference should be .462117. Bernstein's two-sided bound at tolerance .14 is

$$
 2\exp[-100000(.14)^2/(2(512r(1-r)+257(.14)/3))]<.001 .
$$

Calibrate the level gap, initial excitation fraction, independence and missed flips separately. Propagate their allowed ranges through the mean and variance before rejecting a discrepancy. Common temperature drift between arms can dominate this small difference. A classical coin array gives identical count statistics. This calorimetry tests work only. Measuring the entropy term would also require a justified distributional model or state reconstruction. All reported tests are calculations.
