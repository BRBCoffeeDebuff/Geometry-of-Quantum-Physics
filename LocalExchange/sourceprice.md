# 83N · The cheapest source behind a quiet port

[Index](README.md) · [Prior work and test design](sourceprice-protocol.md) · [Program](sourceprice.py) · [Data](sourceprice-data.csv) · [Entropy](sourceprice-entropy.csv) · [Finite cases](sourceprice-finite.csv) · [Loss](sourceprice-loss.csv) · [Signs](sourceprice-phases.csv) · [Trials](sourceprice-trials.csv) · [Replay](README.md#replay)

**A minimum energy budget can identify the source even when the device is unknown.** Keep one beam at home and send the other through a box. Mix the returning light with the beam at home. If one exit goes perfectly quiet and the reference gets the smaller share on reversing the splitter, the outgoing signal from the source had to carry at least as much entropy as the reference. Matching that minimum leaves no room for a third party to hold part of the original pair.

For example, verify that the reference is thermal with one photon on average. Allow the source at most one photon on average in the signal. Use the one-third splitter below. The original pair must be pure and entangled. It has exactly matching photon numbers. Yet the beams at the final splitter can be made by measuring the signal and preparing a fresh beam. They are separable. Entanglement can be necessary **earlier** than the place we look for it.

![Excess signal entropy against the share of the purifier held outside the channel. The direction depends on which arm gets more. A sign flip can be hidden by a matching device.](sourceprice.png)

The left panel explores one family of explanations of the very same output. Moving the hidden information away from the device costs signal entropy. The right panel exposes an ambiguity. Change a sign in the source and undo it in the box. All measurements downstream stay the same. A separate joint test of the two original beams can see the sign.

## Setup and verdict

Take one use in ordinary bosonic quantum mechanics, with number measured in photons above vacuum. The source emits finite-energy modes $R,A$. A fixed trace-preserving local channel $\Phi$ takes only $A$ to $B$. No shared source flag, return path to $R$, or extra signal mode is available. All internal noise independent of the source can be included in an isometry $A\to BF$. A purifying system $E$ of the original pair stays outside. These restrictions matter even when there are no Gaussian assumptions.

For $0<\alpha<1/2$, put $s=1-\alpha$ and $x=\alpha/s$. Use annihilation operators with the mode names. Require exact vacuum in $c$ after the real passive rotation

$$
c=\sqrt{s}\,R-\sqrt{\alpha}\,B,\qquad
d=\sqrt{\alpha}\,R+\sqrt{s}\,B.
$$

Then, with entropies in nats,

$$
S(A)\ge S(R),\qquad
S(A)=S(R)\quad\Longleftrightarrow\quad RA\text{ was pure}.
$$

The equivalence concerns sources achieving the required silence. For a thermal reference of mean $r$ this implies $\langle N_A\rangle\ge r$. At equality the pair is a number-matched squeezed pair up to arbitrary number phases on $A$. This comparison counts energy in the **one transmitted mode** at the specified frequency. Energy for the box, local oscillators and source pump is outside the bound.

## Why the smaller arm matters

The pure state of $RBEF$ becomes a product of vacuum in $c$ with a pure state of $dEF$. Thus, even with $E$ retained, $R$ and $B$ are the results of pure loss of transmissivity $\alpha$ and $s$ on the same input $d$. A known sign convention on a reflected arm is harmless. In particular

$$
\rho_{ER}=(\mathrm{id}_E\otimes\mathcal L_x)(\rho_{EB}).
$$

This is an identity of two marginals. It requires no second copy of the beam. The energy of $d$ is $\langle N_R\rangle/\alpha$, hence the entropies of $R,B$ are finite. Also $S(E)=S(RA)\le S(R)+S(A)$ is finite.

Write $u=S(E|R)=S(A)-S(R)$ and $v=S(E|B)$, using purification before the device. Weak monotonicity (strong subadditivity with a purifier) gives $u+v\ge0$. Processing $B$ by local loss gives $u\ge v$. Thus $u\ge0$. The minimum of $S(RE)$ over purifications of this output $RB$ is the **entanglement of purification**. Taking $E$ trivial attains $S(R)$. The value also follows by balancing the two arms with a local loss and applying the [symmetric support argument and monotonicity](sourceprice-protocol.md) in its domain. The question here is which preparations can attain it.

### Equality forces the outside system to be trivial on the state

If $u=0$, then $v=0$ and $I(E:B)=I(E:R)=S(E)$. There was no loss of relative entropy between $\rho_{EB}$ and $\rho_E\otimes\rho_B$ through the above local attenuation. By the [relative entropy recovery theorem](sourceprice-protocol.md) on separable Hilbert spaces the two states can both be recovered. The Petz map for this product reference and local channel acts as identity on the support of $\rho_E$ times a recovery on $R$ alone. This follows by cancellation of the $\rho_E$ factors in the formula, also for each modular rotation and their average. Use the support version of the theorem, extending the recovery on unused inputs as necessary.

Here is the optical ingredient. For $0<x<1$, $\mathcal L_x$ strictly shrinks the trace distance between **any two distinct states**. For equality the two positive parts in the Jordan decomposition of their difference would have to emerge with orthogonal supports, since the trace norm of a difference of positive operators equals the trace of their sum only in that case. It suffices to rule out orthogonal images of any two pure inputs $a,b$, by resolving mixtures spectrally.

Let $V$ mix the input with vacuum. If the retained supports were orthogonal, every retained component of $Va$ would be orthogonal to every retained component of $Vb$, expanding in an environment basis. Therefore tracing the retained beam out of $V|a\rangle\langle b|V^\dagger$ would give zero. That trace is the complementary pure loss $\mathcal L_{1-x}(|a\rangle\langle b|)$ up to a fixed phase. It is injective. On trace-class operators the Weyl characteristic function transforms as

$$
\chi(w)\mapsto e^{-x|w|^2/2}\chi(\sqrt{1-x}\,w).
$$

The multiplier is positive and the argument ranges over the whole plane. This contradicts $|a\rangle\langle b|\ne0$.

Now condition on **any** effect on $E$ of nonzero probability. Its conditional state of $B$ and the unconditional state would both be recovered perfectly after loss. Recovery cannot increase trace distance. The two states must agree. Effects separate states, so $EB$ is a product. Hence $S(E)=0$ and $RA$ is pure. The converse follows from equal Schmidt spectra. Strict contraction has no uniform ratio below one. For vacuum versus number $n$ the output distance is $1-(1-x)^n$.

## What the energy test determines

Let $\tau_r$ be thermal, $g(r)=(1+r)\log(1+r)-r\log r$. Relative entropy to the Gibbs state gives $S(A)\le g(\langle N_A\rangle)$ with equality only for a thermal marginal. If $R=\tau_r$ and the signal budget is $r>0$, both marginals are $\tau_r$. Its number eigenvalues are nondegenerate. With $z=r/(1+r)$ the source must therefore be

$$
\sqrt{1-z}\sum_{n\ge0}z^{n/2}e^{i\theta_n}|n,n\rangle .
$$

Choose the matched setting $z=x$. For $D|n\rangle=e^{i\theta_n}|n\rangle$, [83L](darkprobe.md) then fixes $\Phi\circ\mathrm{Ad}_D$ on all inputs as the unit-gain quantum-limited phase conjugator. Briefly, the loss of $d$ to $R$ is injective, so $d$ is thermal of mean $(1+x)/(1-x)$, and $RB$ is fixed. Measuring $A$ by heterodyne with result $w$ and preparing $|\bar w\rangle_B$ on the unphased pair gives this same $RB$ since $R$ is left in $|\sqrt x\,\bar w\rangle$. Every matrix unit of the channel is recovered from a block of $RB$ by dividing by its nonzero source weights. This last operation becomes poorly conditioned for large number.

One cannot drop $D$. Changing only $\theta_2$ to $\pi$ goes beyond a shift of time origin. A compensating device hides the change exactly. For $x=1/2$ omitting the compensation lights the port on about **37.11%** of launches.

## Where it breaks

* For $\alpha=1/2$, split a mixed thermal bright mode against vacuum and take $A=B$ with an identity device. Equal entropies and perfect cancellation coexist with a separable mixed source. Above one half that same construction gives $S(A)<S(R)$.
* A mean alone cannot verify thermality. Use a coherent reference of mean $r$, any pure independent signal of mean $r$ and a device making the matching coherent beam of mean $r/x$. Cancellation is exact. Additional source labels or many degenerate signal modes also invalidate the relevant inference.
* The geometric relation is between two losses from a single occupied mode. An entanglement measure also studied in [holography](sourceprice-protocol.md) arises from minimizing over ways of assigning missing information. No spacetime or bulk duality follows. The calculation presupposes occupation numbers, local channels and quantum entropy. If a calibrated phase standard and direct state measurements are available, checking the two squeezed-state annihilation relations is a shorter conventional test for a specified pure pair. The present route allows unknown number phases.

## Independent checks and a small falsification test

Purify a thermal bright mode of mean $\mu$ by a two-mode squeezed partner. Split the first into $R,B$ and the partner into $E,F$ with fraction $y$ to $E$. Each purification describes a possible source and isometry by Schmidt decomposition across $RE$ versus $BF$, allowing an unused part of the channel space. This construction tests the entropy statement without imposing the minimum energy condition. The Gaussian covariance has local variances $1/2+\alpha\mu,1/2+y\mu$ and opposite quadrature cross terms of magnitude $\sqrt{\alpha y\mu(1+\mu)}$. Its two symplectic occupancies are

$$
\frac{\sqrt{(1+\alpha\mu+y\mu)^2-4\alpha y\mu(1+\mu)}
 \ \pm(\alpha-y)\mu-1}{2}.
$$

Sum $g$ of these values. At $x=1/2,\mu=3,y=1/4$ the excess is 0.370304 nats. A separate Fock construction recurses on creation operators and takes singular values of each fixed number-difference block. All final entropy discrepancies are under $10^{-8}$ nats at cutoff 144. At $x=2/3$ the cutoff 64 still misses by up to $0.000083$. An early control used amplitudes for the $B$ probabilities and failed beyond balance. Squaring before the partial sum and checking against an independent reversed splitter fixed this numerical error. The [finite controls](sourceprice-finite.csv) include nonthermal and gapped spectra.

For the sign test the heterodyne integral in total number $n$ gives a rank-one block with amplitudes $\sqrt{(1-x)x^i\binom ni/2^{n+1}}$ for reference number $i$. This follows by integrating the common radial power with weight $e^{-2|w|^2}$ after phase integration. Compare direct splitter exponentiation with the squared factor $(1-2\Pr\{\mathrm{Bin}(n,\alpha)=2\})^2$ on each geometric total weight $(1-x)((1+x)/2)^n/2$.

To test for a hidden sign even with compensation, divert independent copies **before** the box. Count projection onto $(x|00\rangle-|22\rangle)/\sqrt{1+x^2}$, scoring every other event as zero. At $x=1/2$ the probabilities are 0 and 0.4. With independently verified absolute probability error at most 0.01, reject the plain source on 16 or more hits in 128 independent launches. The two binomial errors are below $7\times10^{-12}$ within this two-hypothesis comparison. This needs a trusted joint phase-sensitive projector and the same source in both paths. Test phase drift, efficiency and routing on known superpositions first. A null result does not exclude phases on other levels. The other two $x$ values are numerical checks only. No count of quiet launches certifies exact silence or ideal thermal statistics.

Run `python3 -B LocalExchange/sourceprice.py` with the [recorded environment](README.md#replay). The checks use deterministic sums and separate cutoff refinement. No experimental data or distinction from quantum mechanics.
