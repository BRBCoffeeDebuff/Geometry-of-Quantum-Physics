# 29J · The return-to-blank identity

[Picture and test](memory.md) · [Prior theorems and protocol](memory-protocol.md) · [Code](memory.py)

A written record has to be supplied at the beginning of the corresponding backward history. Randomize that initial record and use how often it returns to blank. All other reverse histories count as attempts. This is a weighted application of the absolute-irreversibility identity, [Murashita et al., Eq. (12)](memory-protocol.md).

## 1. A reversible counterexample with no switching work on the endpoints

Take two three-level systems with energies 0,1,2 and a degenerate pointer bit. Write $x=11$, $l=02$, $r=20$. Only $|x,0\rangle$ and one vector v are coupled by the integrated generator

$$
h=\theta(|v\rangle\langle x,0|+|x,0\rangle\langle v|).
$$

Choose $v=e^{i\phi}|x,1\rangle$ or $v=(e^{i\phi}|l,1\rangle+e^{i\psi}|r,1\rangle)/\sqrt2$. Both generators commute with total bare energy. Use $U=e^{-ih}$ and $U^T=e^{-i\bar h}$ as forward and reversed gates, in time-even bases. We have made no allowance for power dissipated in the control circuitry. Both bit values report zero change in both systems.

For initial Gibbs probabilities p, the only active blank input has weight $p_x$. Both devices flag with probability $t=p_x\sin^2\theta$, even in reverse from a blank. In the second device the energies change by $(1,-1)$ or $(-1,1)$ with probabilities $t/2$ each. Thus every component mean is unchanged. The [29I](exchange-proof.md) expression applied naively to fresh reverse labels is identically zero at **all** temperature rows. The conditional reciprocity premise has failed. For example $x,0\to l,1$ is paired with $l,1\to x,0$, while $l,0$ is stationary. Even matching all forward and fresh reverse bit distributions cannot check that premise.

Let $w_b$ be the probability of ending blank in reverse given initial bit b. In both devices $w_0=1-t$. In the first $w_1=t$. In the second,

$$
w_1=(p_l+p_r)\sin^2\theta/2=t\cosh(\beta_1-\beta_2).
$$

This follows by projecting the diagonal thermal state onto v, with no cross term. A fair reverse bit gives $(w_0+w_1)/2$. This proves the contrast, its disappearance at equal temperatures and the $\sin^2\theta$ dependence. The forward energy distribution in the second device loses t at x and gains $t/2$ at each neighbor. Its total variation distance from the original distribution is t. The initial two-level memory is enough even though no direction has been recorded.

## 2. General correction with an explicit memory

Use the decoupled cyclic endpoints and full fixed support of [29I](exchange-proof.md), with the physical memory now separate from the thermal systems. Its forward input is the definite state 0. Resolve every final memory microstate b, or implement the corresponding mixture over its whole sector. It can include an idle symbol. Write $a_b=\beta\cdot r_b$ for the reported energy vector contracted with inverse temperatures, $\Sigma=\beta\cdot(E_y-E_x)$, and $s=\Sigma-a_b$. Include all other relevant degrees of freedom in the energy and preparation law. With time-reversed bases understood and $L_{yb,x}=|U_{yb,x0}|^2$, the paired path probabilities are

$$
F(x,y,b)=p_x L_{yb,x},\qquad
R(y,b,x,0)=p_y q_b L_{yb,x}.
$$

Here q is any strictly positive normalized reverse preparation of the memory, independent of y. It need not equal the forward output law. Use the correct time-reversed code states even if they are physically distinct. The remaining reverse paths end outside the initial memory subspace. Since $p_y/p_x=e^{-\Sigma}$,

$$
\begin{aligned}
W&=\mathbf1_{\{M_{\rm end}=0\}}\frac{e^{a_{M_{\rm start}}}}{q_{M_{\rm start}}},\\
\mathbb E_R W&=\sum_{x,y,b}p_y L_{yb,x} e^{a_b}=\mathbb E_F e^{-s},\\
G&=\beta\cdot(\langle E_f\rangle_F-\langle E_i\rangle_F)
-\langle a\rangle_F+\langle W\rangle_R-1\\
&=\mathbb E_F(e^{-s}-1+s)\ge0 .
\end{aligned}
$$

The minus one is charged once per trial. No normalization conditional on a return is permitted in this formula. A zero forces $s=0$ almost surely by strict convexity. A spanning set of inverse temperatures for the same apparatus and support gives $Q=r_b$ on every populated transition in a finite model. The [finite-error bounds](exchange-proof.md) apply to this corrected G with new confidence limits on the reverse term. No observation of a particular hidden path is needed. Maintaining the gate while changing temperatures, reproducing the physical reverse, projective endpoint statistics and full coverage are substantive assumptions.

**Two different omissions.** A reverse ending outside blank is a known zero contribution. Failing to prepare some initial codes instead subtracts $\mathbb E_F[e^{-s}\mathbf1_{\{q_b=0\}}]$ from G if their terms are set to zero. At the main setting, preparing only blank in the second model would give $-.032453$ by this truncated formula, compared with the correct $.089640$ and the naive fresh-label value zero. A negative score can expose failed assumptions. An omitted bath that exchanges energy, as in [29I](exchange-hidden.csv), remains invisible to this repair. With a noisy forward preparation h on known time-even basis states c, the same derivation replaces the indicator in W by $h_{M_{\rm end}}$ if the report depends only on b. Unknown initialization correlations can spoil this extension.

## 3. Which reverse preparations are practical?

For d reachable codes a data-independent ceiling is $C(q)=\max_b e^{a_b}/q_b$. Multiplying by $q_b$ and summing shows $C\ge Z=\sum_b e^{a_b}$ with equality exactly at $q_b=e^{a_b}/Z$. Then W is simply Z times the return indicator. This optimizes the maximum **possible weight** over independent mixtures with no knowledge of the reverse efficiencies. When they are known, $\mathbb E_R W^2=\sum e^{2a_b}w_b/q_b$ is minimized by $q_b\propto e^{a_b}\sqrt{w_b}$ by Cauchy–Schwarz, removing only proven zero terms. Estimating these efficiencies would require separate pilot data.

The counterexample to confusing the two optimizations is [the five-state counter](memory-counter.csv). Add the source tag $j_x$ modulo five before the 29I gate, then subtract $j_y$ afterward. On reachable pairs the difference equals the signed transfer tag. The transpose with a fresh blank independently records the opposite difference for each reversed pair. Thus **a special fresh-blank instrument can work** even though it does not start each microscopic reversal with the correct code. The corrected formula also works. At row A and a complete quarter diversion, the score is .0183582 for both policies. Moving from uniform to the smallest maximum weight reduces the ceiling from 36.945 to 10.524, increases variance from 6.673 to 9.761 and reduces actual returns from 20% to 9.767%. A demonstrably reciprocal simpler meter is preferable here.

## 4. Reset and verification

For a dephased isolated register with marginal law u, reset locally to blank with an initially independent thermal bath at temperature $T_b$. [Reeb and Wolf, Theorem 3](memory-protocol.md), require heat into the bath at least $k_BT_b[H(u)-S_{\rm final}]$ for entropy in nats. Perfect erasure is an ideal limit for a mixed input and a finite positive-temperature bath of full rank. At the main setting $H(u)$ is .14317 forward and .68912 after the moving reverse gate, compared with $\log 2$ for preparing the fair bit from blank. The latter entropy increase can supply free energy in a reversible isothermal expansion of a degenerate bit. These separate erasure bounds cannot just be added to obtain a net cycle cost. A side register, correlations kept for uncomputation, noisy erasure, energy splittings and control work change the accounting. The numbers do not imply a fixed cost per event.

The [solver](memory.py) constructs joint exponential gates, enumerates every endpoint, checks reverse density propagation and uses the independent two-state formula. It includes 150 seeded Haar gates at two preparations each. [Support controls](memory-support.csv) retain the missing mass. Complete enumeration has no quadrature or time-step error. The binomial design and simulated frequencies are separate from the $10^{-9}$ algebra checks. Nothing here derives the choice of one history from the unitary. The endpoint rule for probabilities was assumed throughout.
