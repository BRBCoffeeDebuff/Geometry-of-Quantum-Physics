# 73K · How much can the best decoder recover?

[Index](README.md) · [Prior work and test design](oneexit-protocol.md) · [Program](oneexit.py) · [Data](oneexit-data.csv) · [Checks](oneexit-checks.csv) · [Mixed flag](oneexit-switch.csv) · [Power](oneexit-power.csv) · [Trials](oneexit-trials.csv) · [Replay](README.md#replay)

**How much of a signal is still in the memory if one specified state of the outgoing wave appears 62.5% of the time?** For a two-state signal and an initially pure receiver, some decoder on the memory alone can get an entangled pair back at least **56.25%** of the time. That is better than the 50% ceiling for a memory that keeps only a classical record.

One added switch changes the answer. With probability one quarter store the entire signal. Otherwise let it leave and store nothing. The outgoing test still passes 62.5% of the time. Even a decoder that knows the switch position gets only **43.75%**. The switch starts in a mixture. Its inaccessible purification matters.

![At left, sharp guarantees at several signal dimensions. At right a flag selected from a mixed preparation gives a lower optimal return than any pure start at the marked outgoing probability.](oneexit.png)

These are **optimal** recovery probabilities, unlike the particular inverse in [73J](threeblanks.md). The write interaction determines how to align a decoder. The outgoing probability guarantees the existence of a good alignment in the pure case. It need not tell us how to build it.

## The sharp guarantee from one probability

Fix a d-dimensional code, $d\ge2$, a pure initially independent receiver and a reversible write. On the input code this is an isometry
$$
 V:\mathbb C^d\longrightarrow P\otimes M.
$$
P includes everything the decoder cannot access, M the whole accessible memory. For uniform input, measure the probability a of one fixed rank-one projector $|0\rangle\langle0|$ on P. An energy eigenspace with unknown degeneracy is insufficient. Ignore P completely on separate recovery launches. Feed in half of $|\Omega\rangle=d^{-1/2}\sum_i |i,i\rangle$ and apply any deterministic quantum channel from M to the original code. Let $F_*$ be the best Bell return per launch. No conditioning, input optimization or assistance from P is allowed.

Put $k=\lfloor da\rfloor$, $u=da-k$. Then
$$
 \boxed{F_*\ge B_d(a)=\frac{\max\{1,(k+\sqrt u)^2\}}{d^2}.}
$$
For **every** value of a there exists a write attaining this bound. Allow arbitrary output dimensions large enough for the examples. No claim that all dimensions attain it. The function is continuous and nondecreasing. On the interval from $k/d$ to $(k+1)/d$ its square-root term comes from a single partly transmitted direction. At $a=1$ full recovery follows. At $a\le1/d$ the one probability cannot guarantee improvement over a constant output.

### Lower bound

Expand V in a basis of P with first member 0. The components $A_j$ obey $\sum_j A_j^\dagger A_j=I_d$ and $\operatorname{Tr}A_0^\dagger A_0=da$. Correct the polar part of $A_0$ with a partial isometry $D_0$ from M to the code, so $D_0 A_0=|A_0|$. Complete this contraction to a trace-preserving decoder on the unused memory subspace. This **same** decoder is used regardless of j. By the [conventional fidelity calculation and polar correction](oneexit-protocol.md),
$$
 F=\frac1{d^2}\sum_{\ell,j}|\operatorname{Tr} D_\ell A_j|^2
 \ge\frac{(\operatorname{Tr}|A_0|)^2}{d^2}.
$$
Write $x_i$ for its squared singular values, padded by zeros. They belong to $[0,1]$ and sum to $da$. The minimum of $\sum_i\sqrt{x_i}$ occurs with k ones, at most one partial entry u and the rest zero. Indeed shifting weight between any two fractional entries until one hits an endpoint cannot increase the minimum, by concavity. This proves the square-root bound. A fixed output independent of the memory also achieves $1/d^2$.

### Upper certificate and equality

Let $\rho_{RM}$ be the joint state of retained reference and memory after discarding P. For any positive Y on M with $I_R\otimes Y\ge\rho_{RM}$ one has $F_*\le\operatorname{Tr}Y/d$. Apply the decoder to both sides and take the Bell expectation. Trace preservation gives the inequality. This is the weak side of the [conditional min-entropy program](oneexit-protocol.md), sufficient to prove optimality here.

When $k\ge1$ take M to have dimension d. Let $s_i$ be k ones followed by $\sqrt u$ if there is room and then zeros, starting at $i=0$. Use
$$
 A_0=\operatorname{diag}(s_i),\qquad
 A_{i+1}=\sqrt{1-s_i^2}\,|0\rangle\langle i|\quad(1\le i<d).
$$
This is a physical isometry because the squares sum to the identity. The identity decoder attains $S^2/d^2$ for $S=\sum_i s_i$. For the upper certificate take $Y=(S/d)\operatorname{diag}(s_i)$. On the span of $|i,i\rangle$, domination follows from
$$
 |\sum_i s_i z_i|^2\le S\sum_i s_i|z_i|^2.
$$
On the orthogonal loss directions $|i,0\rangle$ it follows from $S\ge1\ge1-s_i^2$. This certifies the optimum for **all** decoders. At $a\le1/d$ let M output a fixed pure state and send the entire signal to d orthogonal vectors in P. In dimension $d+1$ orient the first vector to have squared overlap $da$ with the test state, all others perpendicular. Then $F_*=1/d^2$. All these isometries can be extended to unitaries by completing orthonormal bases.

## What changes physically

For a qubit with $a\ge1/2$, transmit the ground label unchanged. Transmit the other label with amplitude $\sqrt{2a-1}$ while the remaining amplitude exits into P. This is ordinary amplitude damping. At $a=.625$ the amplitude is .5, giving $(1+.5)^2/4=.5625$. More generally the guarantee beats the [classical-record bound](blankspace.md) once $a>2-\sqrt2$. The old $a^2$ guarantee by itself would require $a>1/\sqrt2$. This improvement uses purity of the start and freedom to choose the decoder.

In the [mixed control](oneexit-switch.csv) use an independent classical flag, store the incoming qubit with probability $x=2a-1$ by swapping it into an initially empty register, otherwise leave the incoming qubit outside. Keep the flag. The specified outgoing state has probability $x+(1-x)/2=a$. Conditioned on storage the best return is one. On the other branch the reference is maximally mixed and uncorrelated with M, hence the return is $1/4$ for every decoder. Thus $F_*=x+(1-x)/4$. The apparatus is a unitary controlled swap. Including the flag's purifier among the inaccessible outputs changes the rank-one test. The flag example disproves the pure-start bound for an arbitrary mixed receiver. It need not be the worst possible mixed device. A value below .5 also does not prove that its memory is classical.

Changing only the sign of the second transmitted amplitude in the pure example, while keeping the old decoder, gives $(1-.5)^2/4=.0625$. Correcting the phase restores the optimal value. Thus **one low score cannot upper-bound the best possible decoder**. This is also why knowledge of the forward action on the code is useful even if no complete inverse is available.

## Test, errors and scope

Use separate uniform-input projections and matched decoder trials. Independently calibrate the rank-one test, initial purity, amplitudes and phase, loss directions, access to all retained modes, state preparation and the Bell analyzer. Use an engineered damping device with verified alignment for a direct comparison. For a general unknown device the existence theorem alone gives no guarantee for a chosen decoder. Establish a response model or an upper certificate before using experimental data to exclude good recovery.

At one fixed sample size take the lower one-sided exact binomial bound on a minus .002 and the upper one on the matched return plus .003. Clip to probabilities. Use .0005 in each tail. Reject the **combined device and decoder specification** if the upper return is below $B_2(a_L)$. With [100,000 simulated trials per arm](oneexit-trials.csv), 62,383 projections give a minimum .55002. The matched run gave 56,230 returns, the switch 44,133 and the sign error 6,189. The latter two would reject that combined specification for different reasons. [Power](oneexit-power.csv) uses the lower .0005 calibration quantile, adverse biases and the independent binomial probability of sufficiently few returns times .9995. At 5,000 per arm the sufficient bound exceeds .983 for the switch. Additional confirmatory sizes or devices need a split budget. All trials including failed returns count.

The [program](oneexit.py), seed 73011, uses no feedback to the simulated write from the bound. It compares direct propagation of the joint state, sums of squared traces, dual positivity and matching objective values on [444 cases](oneexit-data.csv). The [96 random tests](oneexit-checks.csv) include complex isometries, rectangular memories and rotated outgoing bases. For qubit-to-qubit maps it independently maximizes over unitary corrections. Writing the unitary up to global phase as a real unit vector of coefficients of $I,iX,iY,iZ$ reduces the objective to a four-dimensional real quadratic form. The largest eigenvalue gives its maximum. The [known qubit result](oneexit-protocol.md) ensures sufficiency for those maps. Numerical certificate and trace discrepancies are below $10^{-15}$ in the stored tables. Grid cases are mathematical checks.

**Assessment.** One population can constrain the best achievable phase recovery even without probing the memory. This is geometry of singular directions of a quantum map. It still assumes the quantum probability rule, pure preparation, an entangled reference and access to the appropriate decoder. It has no separate prediction of record formation or a universal action. Next, ask what can be deduced when several disjoint regions each look almost empty.
