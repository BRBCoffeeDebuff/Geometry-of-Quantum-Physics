# 34U · A finite energy bound for a collective memory

[Physical explanation](array.md) · [Screen and fixed test](array-protocol.md) · [Solver](arraybank.py)

## 1. Comparison without a microscopic model of the upper levels

Use finitely many matched frequencies $\ell\le\omega_j\le h$, $\ell>0$. The source lowering maps $W_j$ obey the energy lowering covariance and $\sum W_j^\dagger W_j\le H$ of [34J](budget-proof.md). Each of $M$ independent memory elements has nonnegative energy $H_s$, an initially occupied vacuum $0$ of energy zero and orthonormal single states $|j\rangle$ of energies $\omega_j$. Its maps $C_{js}$ obey the same lowering and energy restrictions. Require the calibrated links

$$
 C_{js}^\dagger|0\rangle=\sqrt{\omega_j}|j\rangle .
$$

Then $C_{is}|j\rangle=\delta_{ij}\sqrt{\omega_j}|0\rangle$, because the calibrated projection alone uses the entire budget of $|j\rangle$. The vacuum has no downward response. Higher levels and their interactions can differ among elements. No other inter-element interaction acts during the test.

Define $B_j=M^{-1/2}\sum_s C_{js}$ and the reference $B_j^0=\sqrt{\omega_j} b_j$ on ordinary boson memory. Compare (in the interaction picture)

$$
V=\sum_j k_j(t)B_j^\dagger W_j+\mathrm{h.c.},\qquad
V_0=\sum_j k_j(t)(B_j^0)^\dagger W_j+\mathrm{h.c.}
$$

These conserve the respective total bare energies. By Cauchy–Schwarz $\sum_j B_j^\dagger B_j\le\sum_s H_s$, so $|k_j|\le1$ also ensures nonnegative combined instantaneous energy. The comparison uses the same controls on the two systems. The single uncontrolled higher link in the deliberately broken example does not satisfy this premise.

Fix a total-energy cutoff $E$. Put $n=\lfloor E/\ell\rfloor\le M$. Embed the ideal memory into the physical array by the isometry $J$ that maps each occupation vector to the normalized equal superposition of assignments of its occupations to **distinct** sites. Tensor $J$ with identity on all other systems. It preserves energy. The case $n=0$ is trivial. For $n>0$ set

$$
d_M=1-\sqrt{1-n/M},\qquad
D_M=2\sqrt{E(E+h)}\,d_M+\sqrt{2Ehn/M}.
$$

For the full schedule (one or more sequential exchanges), let $K_{\rm run}=\int\sum_j |k_j(t)|\,dt$, counting every stage. Then the deviation in vector norm for any unit input in the ideal energy range satisfies

$$
\boxed{\ \|(U J-JU_0)\phi\|\le K_{\rm run}D_M.\ } \tag{1}
$$

The ideal and physical propagators are $U_0,U$. The controls can be complex. For a sequential exchange with a different endpoint, use the same bank and a total cutoff covering all parties. The estimate is uniform over allowed upper levels, independent of the number of intermediate visits. For a specified pure ideal target at the end, the squared overlap is at least $(1-(K_{\rm run}D_M)^2/2)_+^2$ by the real part of the inner product. If an input has an energy tail, its norm above the cutoff must be added to any truncation analysis. The fixed-energy statement is not uniform over arbitrary coherent amplitudes or modes extending to zero frequency.

## 2. Proof

On a symmetric configuration of $q$ single excitations, lowering via $B_j$ acts as $J B_j^0$ multiplied by $\sqrt{1-(q-1)/M}$. The part of raising into an empty place acts as $J(B_j^0)^\dagger$ multiplied by $\sqrt{1-q/M}$. This follows by counting the $M-q$ free sites for insertion and the possible removals of the new color. Equivalently it is the [multilevel Holstein–Primakoff formula, Eq. 10](https://arxiv.org/pdf/0912.3947#page=3) for the calibrated subspace. There is no requirement that the dynamics outside that subspace is permutation symmetric. Where a raising operator is needed the source has already lost at least $\ell$, so no level above $n$ is required.

The other part of $B_j^\dagger$ attempts to raise a site that is already occupied. The resulting on-site vector is orthogonal to vacuum and **every** calibrated single state by the lowering identities. Different choices of that site therefore lie in orthogonal spaces. On its single-state space $C_{js}^\dagger$ has norm at most $\sqrt{2h}$, since it raises by $\omega_j$ and the lowering norm on energies up to $2h$ is bounded by $\sqrt{2h}$. Let $P_s$ select the single-state subspace of site $s$. On any unit configuration superposition $\xi$ in the image of $J$ at energy at most $E$, including correlations with an external system, the squared norm of the unwanted vector is bounded by

$$
\frac{2h}{M}\sum_s\|P_s\xi\|^2\le\frac{2hn}{M}.
$$

This argument does **not** assume outcomes or add classical probabilities for successive visits. It uses orthogonality for one instantaneous application and allows all subsequent paths back.

For each $j$ in the first direction of exchange, $W_j$ costs at most $\sqrt E$ in norm, the empty-site difference at most $\sqrt{E+h}\,d_M$, and the already-occupied difference at most $\sqrt{2hn/M}$. In the reverse direction the memory lowering error is at most $\sqrt E\,d_M$ and $W_j^\dagger$ costs at most $\sqrt{E+h}$. The adjoint estimate again follows by frequency covariance and the lowering norm at the raised energy. Add the two estimates, weight by $|k_j|$, and sum. All generators are bounded on the respective total-energy intervals. Integrating the derivative of $U(T,t)J U_0(t,0)$ gives (1) by unitarity. The bound continues to hold with an idle external reference because the norm estimates hold after tensoring with identity.

At fixed $E$ and fixed controls the right side is $O(M^{-1/2})$, so the probability deficit from an exact pure target is $O(M^{-1})$ or smaller. For elements with no second transition the square-root collision term vanishes identically, giving $O(M^{-2})$ for that deficit. This is an upper estimate conditional on the model. No claim of an optimal coefficient or general necessity follows.

## 3. Independent finite calculation

Use the two endpoint systems of [34T](relay-proof.md) with $\omega_1=1,\omega_2=r$. Each memory element has the calibrated singles, and can optionally have a pair state $p$ with ordinary two-mode lowering strengths multiplied by $c$, and an extra state $z$ with the two opposite return links of 34T multiplied by $d$. Their stacked outputs are orthogonal. The energy budget holds for $0\le c,d\le1$. Use $c=d=0$ for single occupancy, $(1,0)$ for ordinary and $(1,1)$ for the extended element. In the sector tested, the ordinary element has exactly the same transitions as two oscillators. There is only one excitation of each color globally.

For identical elements use the normalized symmetric configurations with both excitations in the source (pair or extra), on different sites, or on the same site (pair or extra). The other two configurations have only the low or high excitation transferred. If $a,b$ are the instantaneous ordinary exchange speeds and $s=\sqrt{1-1/M}$, the coupling from the first five states to the last two is

$$
L=\begin{pmatrix}
a&a\sqrt r&bs&bc/\sqrt M&-bd/\sqrt{rM}\\
b&-b/\sqrt r&as&ac/\sqrt M&ad\sqrt{r/M}
\end{pmatrix}.
$$

The full matrix is Hermitian with these two off-diagonal blocks and zero diagonal. Unavailable states are disconnected. We use $a=1$ and the high-tone speed of [34S](collect-proof.md#6-what-was-compared). The ordinary oscillator bank gives perfect transfer for these controls. Its classical linear version transfers both tones and their full energy. The blocked and extended elements require a different dynamical model.

**Why the last probability is a square.** Let $U$ be the first exchange and $A=\langle 0_{\rm source}|U|{\rm pair},0_{\rm bank}\rangle$ a bank vector. Only this unnormalized component can finish with the first source empty. The second exchange acts on the bank and an identical empty recipient as $U^\dagger$, with reversed time order and opposite signs. The final target amplitude is $\langle A,A\rangle$. Thus if $p$ is the probability of emptying the first system, the exact final target probability is $p^2$. This calculation retains all attempts. Measuring the state of individual bank elements in between can change the answer.

The [independent calculation](array-check.csv) labels both excitation locations explicitly and adds the extra state at coincident locations. It constructs a sparse graph with $(M+1)^2+M+1$ basis states including disconnected configurations. RK45 evolves this graph and explicitly propagates the unnormalized component through the reverse schedule. DOP853 solves the reduced seven-state equations. Both use relative tolerance $10^{-11}$, absolute tolerance $10^{-13}$. Comparisons through eight sites at all three ratios and sixteen at the primary ratio agree within $10^{-8}$. The code checks norm, mean stored energy from the two species occupations and the final projection. Each edge moves one species while leaving the other intact, so the graph stays at total energy $1+r$.

## 4. Failures and scope

* At $E=4$, $h=3$, $\ell=1$ and $K_{\rm run}=2(\pi/2+\pi/6)$ the [general bound](array-bound.csv) is extremely loose at small $M$. Its guarantee at 65,536 is .974033. The [model-specific calculation](array-data.csv) gives .981743 at eight blocked sites. These statements have different assumptions.
* A [mixed bank](array-control.csv) with alternating extended and blocked elements gives .968422 at eight. Concentrating all the normalized coupling on one extended element gives .259820 regardless of $M$. In the deliberately broken control $d=\sqrt M$, the upper coupling grows to counteract the small amplitude of a repeat visit. In fact the two ordinary columns combine with length one and the extra column remains fixed, so the reduced dynamics has the same failure for every $M$. A uniform upper-link bound is important.
* For the special direct pair pulse of [34T](relay-proof.md#2-a-bound-that-holds-at-the-endpoint), one extended intermediate system has $p=1$ even with just .75 overlap probability with the ordinary internal pair at ratio three. Reversing onto an identical recipient gives [exact recovery](array-pair.csv). This is a simpler two-operation implementation **for the chosen pair only**. The same first pulse does not empty a single-excitation source with certainty. During development a variable used for coincident sites overrode this pulse selector and incorrectly repeated the sheet schedule. The retained independent exponential checks both the .75 intermediate value and full recovery.
* [Primary design](array-test.csv) uses $m=(.9817432360165-.75)/2-.01$ and $\lceil\log(100)/(2m^2)\rceil$ independent trials per design. A separate target analyzer still needs calibration. The finite example relies on precise time reversal, independent memory vacua, a tensor product, common phase, stable controls and equal coupling to all sites. A bank that continuously records individual arrivals is a different apparatus.

[Simulation](arraybank.py) · [Plot](array_plot.py) · [Versions and replay](README.md#replay)
