# 83O · A finite uncertainty budget for infinitely many levels

[Index](README.md) · [Prior work and test design](anglecost-protocol.md) · [Program](anglecost.py) · [Data](anglecost-data.csv) · [Optics](anglecost-lamp.csv) · [Thermal](anglecost-thermal.csv) · [Flag](anglecost-flag.csv) · [Trials](anglecost-trials.csv) · [Replay](README.md#replay)

**A small angle between two descriptions of a light beam limits how much their uncertainties can differ.** This remains true when somebody else holds a quantum memory of the beam. One measured quantity, mean photon number, can control the entire infinite ladder. Rare bright pulses still count.

The angle here compares quantum states. Zero means identical, a right angle means perfectly distinguishable. It is the shortest angle between pure states describing the beams together with everything we left out. Conditional entropy measures uncertainty about the beam given the memory. Its sign can be negative when they are entangled.

![Logarithmic growth is needed at high energy. The shortcut of using one plus the mean as a dimension fails for thermal states at low energy.](anglecost.png)

For the [quiet-port experiment](sourceprice.md), take the actual reference and compare it with a substitute made by dimming the other returning beam. Perfect cancellation made those descriptions identical, even for an observer who kept some part of the source. With ten million independent launches and zero hits at 90% or better sensitivity, a specified 99% one-sided procedure bounds the difference by **0.00886 nats** if both means are at most one and the splitter sends a third to the reference. This is a bound on a difference of entropies. Identifying the source needs further steps.

## The result

Let $X$ be one oscillator with number operator having levels $0,1,\ldots$ of multiplicity one. Let $M$ be any quantum memory on a separable Hilbert space. Take two states of $XM$ with both means on $X$ at most $H$. Write $\theta=\arccos\|\sqrt\rho\sqrt\sigma\|_1$ in radians, using the unsquared fidelity. Use nats and $S(X|M)=S(X)-I(X:M)$ so even infinite memory entropy is allowed. Define

$$
L(h)=6\,\operatorname{arcosh}\left(
  \left[(2h+1)^2\sum_{n=0}^\infty(n+1+h)^{-2}\right]^{1/3}
\right).
$$

Then

$$
|\Delta S(X|M)|\le \theta L\big(H/\cos^2(\theta/2)\big).
$$

An upper bound $\Theta\le\pi/2$ on the angle works throughout, since the proof uses an upper bound on path energy. The coefficient is deliberately simple and loose at low energy. The trivial $2g(H)$ bound can also be taken, with $g$ the thermal entropy in [83N](sourceprice.md). At high $H$ the local coefficient is $2\log H+O(1)$. The leading term cannot be lowered uniformly.

## Proof

Use the [Tan and Tan great-circle method](anglecost-protocol.md). The point that needs checking is how to pay for infinitely many possible values of $X$.

**One budget for each number.** Work first in finite dimensions. Write $p_i,|i\rangle$ for positive eigenpairs of the joint state and $q_j,|j\rangle$ for those of its memory marginal. On triples $(n,i,j)$ put probability $p_i|\langle n,j|i\rangle|^2$. Set $Z=\log(p_i/q_j)$. Its second moment is exactly the expectation in the joint state of $(\log\rho_{XM}-\log(I\otimes\rho_M))^2$, by expanding both cross terms in the two eigenbases. Logs may be restricted to supports.

For each fixed $n$,

$$
\mathbb E[1_n e^{-Z}]\le1,\qquad
\mathbb E[1_n e^{Z}]\le1.
$$

Here $1_n$ indicates a particular photon number. The first inequality sums squared overlaps over $i$ and then weights by $q_j$. For the second put $u_{in}=\langle n|i\rangle$ on the memory. The marginal dominates $p_i|u_{in}\rangle\langle u_{in}|$ because it sums these positive operators over all $i,n$. Thus $p_i\langle u_{in}|\rho_M^{-1}|u_{in}\rangle\le1$. Multiply by $p_i$ and sum over $i$. This bound handles genuinely noncommuting states.

Let $a_n$ be the number probabilities. By convexity of $\log\cosh$, then Hölder twice, for any $K>0$,

$$
\begin{aligned}
\cosh(\sqrt{\mathbb E Z^2}/3)
&\le \mathbb E\cosh(Z/3)
\le\mathbb E (\cosh Z)^{1/3}\\
&\le \sum_n a_n^{2/3}
\le (K+h)^{2/3}\left[\sum_n(K+n)^{-2}\right]^{1/3}
\end{aligned}
$$

when the mean is at most $h$. The first inequality uses the nonnegative series for $\cosh(\sqrt t/3)$ as a convex function of $t\ge0$. The last line uses $\sum_n a_n(n+K)\le h+K$. Choose $K=1+h$. This proves $2\sqrt{\mathbb E Z^2}\le L(h)$. Keeping the individual probabilities instead also gives $\mathbb E Z^2\le\sum_{a_n>0}a_n\operatorname{arcosh}^2(1/a_n)$ by conditional Jensen. Summing the sector inequalities before Jensen recovers the finite coefficient $2\operatorname{arcosh}d_X$.

**Move along the shortest arc.** Choose purifications with overlap $\cos\theta$ real and nonnegative. Their unit-speed great circle has coefficients $\sin(\theta-t)/\sin\theta,\sin t/\sin\theta$. Their sum is at most $\sec(\theta/2)$. The triangle inequality after applying $\sqrt{N_X}$ gives the asserted energy cap on the whole path. The coincident case is immediate.

For the joint marginal $\omega$ of the moving vector $\psi$, differentiation gives $-2\operatorname{Re}\langle\dot\psi|(\log\omega-\log(I\otimes\omega_M))|\psi\rangle$ with identities understood. Cauchy–Schwarz and the second moment bound give the desired slope. For zero eigenvalues first mix the path with a fixed full-rank state of arbitrarily small weight using an orthogonal purifying flag. Speed cannot increase and the finite-dimensional energy correction tends to zero. Integrate and take the limit.

Finally clip high $X$ levels to vacuum by a trace-preserving operation leaving the low block intact and do the same for the complement of increasing finite projections of $M$. These approximants converge in trace norm, have energy at most $H$, and cannot increase the angle. [Winter's energy continuity bound](anglecost-protocol.md) gives convergence of the conditional entropies. No cutoff remains.

## The measured port gives an angle

Use $s=1-\alpha$, $x=\alpha/s<1$, $R=\sqrt{\alpha}d+\sqrt s\, c$ and $B=\sqrt s\,d-\sqrt{\alpha}c$. With a fresh vacuum $v$, the dimmed substitute is

$$
R'=\sqrt x B+\sqrt{1-x}\,v
=\sqrt\alpha\, d+\sqrt s\,(-x c+\sqrt{1-x^2}\,v).
$$

Thus purifications for $RM$ and $R'M$ can differ by a rotation of $c,v$ before the same splitter. Their overlap is $\sum_n p_n(-x)^n$ with $p_n$ the actual dark-port number probabilities. This follows by retaining the term with all $n$ creations in $c$. It works with any memory untouched by the optics. If $\epsilon=1-p_0$, the overlap is at least $1-(1+x)\epsilon$. Use $\Theta=\arccos\max(0,1-(1+x)\epsilon)$. This improves the simple detour via a projection onto dark vacuum, which costs up to $2\arcsin\sqrt\epsilon$. No projection or discarded trial is needed experimentally.

## Failure cases and controls

* **Mean as dimension fails.** The square-root thermal number amplitudes at mean $h=\sinh^2 t$ have unit angular speed in $t$ since their overlap at separation $u$ is $\operatorname{sech}u$. The entropy slope is $2\sqrt{h(1+h)}\log(1+1/h)$. At $h=0.01$ it is 0.928, exceeding $2\operatorname{arcosh}(1+h)=0.283$. This also precludes the corresponding finite inequality for sufficiently short arcs.
* **Energy cannot be dropped.** Use levels $0,\ldots,d-1$ uniformly. With classical flag in $M$, use an independent maximally mixed $X$ with probability $\cos^2 t$ and a maximally entangled pair with probability $\sin^2 t$. The conditional entropy is $\cos(2t)\log d$. The angle between two nearby such states equals their parameter separation. At $\pi/4$ the absolute slope is $2\log d$ at mean $(d-1)/2$. This gives the high-energy lower bound. A degenerate zero-energy space of arbitrary dimension would likewise defeat a photon budget.
* **A direct cutoff costs accuracy.** Keep levels below $k$ and use an erasure symbol for the rest. Pinching low versus high changes the conditional entropy by at most binary entropy $h_2(p)$ of the tail mass. Removing internal tail structure costs at most $p\,g(H/p)$ by the conditional entropy range. Use $p\le H/k\le1/2$, pay both costs at each endpoint, and use the finite angular coefficient at dimension $k+1$. At $k=\lceil H/\Theta^2\rceil+1$ this gives 0.03498 nats in the ten-million example. This comparison is one explicit cutoff, without optimizing it.

## Reproduction and rejection rule

Run `python3 -B LocalExchange/anglecost.py` in the [recorded environment](README.md#replay), seed 8315. The 80 finite random tests compare derivatives to centered differences (largest error below $9\times10^{-11}$) and operator second moments to the sector sums (below $7\times10^{-15}$). The [optical control](anglecost-lamp.csv) exponentiates splitter blocks, applies independent loss Kraus amplitudes and computes actual fidelities by singular values. At zero lamp probability converting a fidelity within roundoff of one to an angle gives apparent discrepancies of order $10^{-8}$ radians. The analytic and thermal controls are deterministic.

Preselect $x=1/2$, ten million independent identical attempts and a calibrated lower bound 0.90 on the chance to detect **any** nonvacuum input. Zero hits rejects $\epsilon>(1-0.01^{1/n})/0.90$ at size at most 1%. This assumes the click effect dominates 0.90 times the nonvacuum projector across all relevant modes, verified efficiencies, no dead-time selection and a trusted rotation. A number-diagonal detector of adequate minimum sensitivity suffices. Dark counts decrease the chance of passing. Energy caps require independent calibration including tails. Other launch counts and splitter settings are sensitivity analyses. This calculation says nothing about a unique cause of the observed clicks or a deviation from quantum mechanics.
