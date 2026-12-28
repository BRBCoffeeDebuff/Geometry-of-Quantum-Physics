# 33D · Gap verification with independent copies

[Explanation](swap.md) · [Search and protocol](swap-protocol.md) · [Correlated-state check](mirror-proof.md)

## An exact zero

Let $\rho=e^{-\beta H}/Z$ be a finite-dimensional Gibbs state with known $0<\beta<\infty$. Let $T$ be any nonzero transition contraction, with reverse $T^\dagger$ available, and let $c=e^{-\beta d}$ for proposed positive gap $d$. Use the Hilbert–Schmidt norm, the square root of the sum of squared matrix entries in any orthonormal basis. Then

$$
W=\|\rho T-cT\rho\|_2^2
=\sum_{ji}|T_{ji}|^2\rho_i^2\left(e^{-\beta(E_j-E_i)}-c\right)^2.
$$

The second equality uses an energy basis, including degeneracies. Full rank and strict monotonicity give $W=0$ exactly when $[H,T]=dT$. Equivalently all transitions of nonzero weight have gap $d$. A zero operator would pass vacuously. A separate success rate is needed. This property does not assert that a subsequent detector gets the entire gap or that a single angular frequency has been independently established.

The [paired-state proof](mirror-proof.md) at inverse temperature $2\beta$ uses square roots of the Gibbs weights at that temperature. These amplitudes equal $\rho_i/\sqrt{\operatorname{Tr}\rho^2}$. Its dark probability is therefore

$$
p_-(2\beta)=\frac{W(\beta)}{2(1+c^2)\operatorname{Tr}\rho^2}.
$$

To match a purified experiment at a fixed temperature the mixed copies must have half the **inverse** temperature. This identity concerns probabilities. The two preparations do not have the same correlations.

## Three signed experiments

Expand $W=B_2+c^2 A_2-2c M$ with

$$
B_2=\operatorname{Tr}(\rho^2TT^\dagger),\quad
A_2=\operatorname{Tr}(\rho^2T^\dagger T),\quad
M=\operatorname{Tr}(\rho T\rho T^\dagger).
$$

All are real and nonnegative. A swap $S$ exchanges entire copies. Its projectors $P_\pm=(I\pm S)/2$ satisfy $\operatorname{Tr}[S(X\otimes Y)]=\operatorname{Tr}(XY)$. This and measuring observables on powers of a density matrix are [known methods](swap-protocol.md). Start each run from $\sigma=\rho\otimes\rho$. The three scores all report $+1$ for a symmetric success, $-1$ for an antisymmetric success and zero for failure.

1. Measure swap first by a projection preserving each sign subspace. Try the reverse transition on copy one. For $E=TT^\dagger$, the mean equals $\operatorname{Tr}[(E\otimes I)(P_+\sigma P_+-P_-\sigma P_-)]$. Since $[\sigma,S]=0$ the difference of projected states is $S\sigma$. The mean is $B_2$.
2. Repeat with the upward transition after swap, so $E=T^\dagger T$ and the mean is $A_2$.
3. Try the upward transition **before** swap. The unnormalized success state is $T\rho T^\dagger\otimes\rho$. Hence the signed mean is $M$.

The first two steps require an appropriate postmeasurement state. Measuring subsystem labels in an arbitrary basis and keeping a classical sign may disturb the later test. The third step must retain the full success map. An apparatus with the right effect $T^\dagger T$ that replaces the output by a fixed state need not give $M$. Complex $T$ poses no transpose calibration here. The reverse effect $TT^\dagger$ must still be known or implemented. Failures must not be divided out.

At $\beta=\log4,d=1$, $B_2=5/225$, $A_2=80/225$ in the four-state example. $M$ equals $20/225$ for straight pairing and $16/225$ for crossed pairing. Thus $W=0$ or $2/225$. This comparison remains within ordinary quantum theory with a separate clock label. The caveat about driven versus closed systems in [33C](mirror-proof.md) still applies.

## When one sample is blind

Restrict to the two bijections with two-dimensional low and high sectors. Write $T=|1\rangle\langle0|\otimes U$ in label order, with $U$ a unitary on the hidden two-dimensional coordinate. Conjugating by the controlled basis transformation $V=|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes U^\dagger$ maps $T$ to $|1\rangle\langle0|\otimes I$. The clock and its two label projectors are unchanged. Each word or linear combination of words formed from $T,T^\dagger$ and those label observables therefore acts on the label alone in this frame. This includes ancillary controls made only out of those words and branch choices based on previous labels.

The transformed thermal state has exactly the same reduced label distribution for either unitary because it is block diagonal and each block retains its trace. Every path probability is a trace against a label effect, so all allowed adaptive experiments on one copy agree. Repeating them on independent fresh samples without a shared hidden-basis operation does not help. The [word test](swap-words.csv) branches for nine rounds, giving 512 records. This is a restriction on the available operations. Full tomography, thermal energy readout, an independently fixed coherent link between the sectors, or coordinated random bases on the hidden coordinates evade the argument. A global swap accesses joint information even though each individual label record agrees.

## Spectators and calibration

For a product spectator $\tau$ with transition $T\otimes I$, the residual is $(\rho T-cT\rho)\otimes\tau$. The squared distance is multiplied by $\operatorname{Tr}\tau^2$. The same holds for each signed expectation. A spectator with $D$ equally likely labels reduces all three by $1/D$ while the probability of a successful transition stays the same. Dividing by purity recovers the ratio in an exact calculation. It also magnifies statistical uncertainty. When system and spectator are proved independent with an identity operation there, simply omitting the spectator from the swap works. No general independence follows from a small interaction region.

With two different temperatures the three signed estimates need not combine to a nonnegative norm. With equal marginals but shared labels they need not combine to zero even for a true fixed gap. The [controls](swap-controls.csv) give −.01762 for a straight map with one warmer copy and .025 with a 10% admixture of a shared classical label at the correct temperature. The correlated thermal double from 33C is itself an invalid input to this independent-copy protocol. The second instrument would see .25 on either map if given that pure state.

## Costs and checks

For $n=2^{22}$ independent pairs in each batch and $w=(1,c^2,-2c)$, let $\widehat W$ be the weighted sum of sample means. If total absolute bias is at most .0005, the null false rejection probability at threshold .004 is bounded by

$$
\exp\!\left[-\frac{n(.004-.0005)^2}{2\|w\|^2}\right]<1.27\times10^{-9}.
$$

This is Hoeffding for independent variables of ranges $2|w_i|/n$. At $W=2/225$ use $W-.004-.0005$ for the positive deviation in the miss bound, giving less than $1.03\times10^{-14}$. The rule requires 12,582,912 pairs. The bounds apply to the primary four-state design alone. At spectator size two even the conservative miss bound becomes trivial. [Raw synthetic counts](swap-test.csv) use seed 3304001 and multinomial draws from success signs and failures. The shown standard errors are computed from second moments. Verify the aggregate bias from independent thermometry, source independence, matching of Hilbert spaces, gate and success-map calibration and swap disturbance. These assurances are experimentally substantial.

The [solver](swap.py) constructs full two-copy projectors, compares the [three outcome laws](swap-events.csv) with the norm, an energy sum, and the independently prepared [purified comparison](mirror.py). Seven operators at three temperatures include a lossy complex rotation and a six-state cascade. [All comparisons](swap-data.csv) agree within $10^{-11}$. The cascade exposed a hard-coded identity size in the earlier purified simulator. It now uses the transition dimension. The original four-state results replay unchanged. Tiny negative signed roundoff at a zero is retained. No laboratory evidence was used.
