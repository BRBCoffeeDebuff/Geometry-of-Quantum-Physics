# 33E · An exact local criterion for a global energy gap

[Explanation](local.md) · [Originality check and protocol](local-protocol.md) · [Three signed measurements](swap-proof.md)

## Theorem

On a finite tensor product let $H$ be any Hermitian Hamiltonian, $\rho=e^{-\beta H}/Z$ with $0<\beta<\infty$, and $T=T_R\otimes I$ any nonzero transition contraction. Choose a region $R$ large enough that $[H,T]$ also acts there alone. For a sum of interaction terms it suffices to take the support of $T$ together with the support of every term that fails to commute with $T$. No condition on commutation between the Hamiltonian terms themselves is needed. Write $\rho_R=\operatorname{Tr}_{R^c}\rho$. For real $d$ put $c=e^{-\beta d}$. Then

$$
\boxed{\quad \rho_R T_R=c T_R\rho_R\quad\Longleftrightarrow\quad [H,T]=dT .\quad}
$$

The left side needs the local state, the operation and $\beta d$. The right side means every active transition of the full system changes its energy by exactly $d$. In particular, the support of the commutator must be justified independently of the measured equality. It cannot be inferred from that equality.

### Proof

Put $X=\rho T-cT\rho$, $Y=[H,T]-dT=Y_R\otimes I$. Then $X_R=\operatorname{Tr}_{R^c} X=\rho_R T_R-cT_R\rho_R$. The inner product with a local operator obeys an exact trace identity. In a full energy eigenbasis, put $u_{ji}=E_j-E_i-d$. Direct expansion gives

$$
-\operatorname{Tr}_R(Y_R^\dagger X_R)
=-\operatorname{Tr}(Y^\dagger X)
=c\sum_{ji}\rho_i |T_{ji}|^2\,u_{ji}(1-e^{-\beta u_{ji}}).
$$

All summands are real and nonnegative since $1-e^{-\beta u}$ has the sign of $u$. Full rank makes the sum zero exactly if every active $u_{ji}=0$. In particular $X_R=0$ implies $Y=0$. Conversely if $Y=0$, then each nonzero $T_{ji}$ connects weights with $\rho_j=c\rho_i$. Thus $X=0$ and also $X_R=0$. This proves both directions. No approximation of $\log\rho_R$ by a truncated local Hamiltonian enters.

This is an elementary application of the same thermal monotonicity behind [energy–entropy balance](local-protocol.md). It exploits a local commutator as in [Bairey et al., Eq. (3)](https://arxiv.org/pdf/1807.04564). Full equilibrium characterization, a spectral gap of the material, weak interactions, decay of correlations and reconstruction of the individual couplings are unnecessary. This note gives no infinite-volume extension or priority claim.

## Finite tolerance

Measure $W_R=\|X_R\|_2^2$ by the [independent-copy protocol](swap-proof.md) applied to the marginal. The two global preparations must be independent. Within either preparation correlations across the cut are allowed. For $A=\operatorname{Tr}(\rho T^\dagger T)>0$, the distribution of energy differences conditioned on an upward success has weights $\rho_i|T_{ji}|^2/A$. If $|u|\ge\epsilon>0$, then $u(1-e^{-\beta u})\ge\epsilon(1-e^{-\beta\epsilon})$. Cauchy–Schwarz therefore gives

$$
\Pr(|u|\ge\epsilon\mid\text{up success})\le
\min\left(1,\frac{\|Y_R\|_2\sqrt{W_R}}{cA\epsilon(1-e^{-\beta\epsilon})}\right).
$$

Here the norm is the Hilbert–Schmidt norm **on the region**, without multiplying by the dimension of the exterior. The numerator has units of energy. A bound on the local energy terms, or directly on $\|Y_R\|_2$, suffices. The exact zero result needed neither. An experimental upper confidence limit on $W_R$ and a lower one on $A$ must include calibration. With $n$ independent pairs per batch, weights $w=(1,c^2,-2c)$ and total bias bounded by $b$, a one-sided upper limit at error probability $\delta$ is $\max(0,\widehat W_R+b+\|w\|\sqrt{2\log(1/\delta)/n})$ by [the previous range calculation](swap-proof.md). Use a separate error allowance for $A$ and for estimates of the Hamiltonian norm. Do not insert the raw signed estimate under the square root.

The inequality can be weak. At coupling .05 for the six-spin uniform example with exact $W_R$, the bound at $\epsilon=.25$ is .18151 for an actual probability .00849. At .35 the raw bound exceeds eight and supplies only the trivial ceiling. A detection of nonzero mismatch and an accurate estimate of its frequency are separate tasks.

## Omit a single interaction

Number the spins $0,\ldots,L-1$. Write $n_0=|1\rangle\langle1|_0$, $Z=|0\rangle\langle0|-|1\rangle\langle1|$, and use the usual $X,Y$ Pauli matrices in this example. Take

$$
T=|1\rangle\langle0|_0,\quad
H=n_0+\lambda Z_0Z_1+H_b,\qquad
H_b=.27\sum_{i=1}^{L-1}X_i+.40\sum_{i=1}^{L-2}Z_iZ_{i+1}.
$$

In these units $d=1$, $[H,T]-T=-2\lambda T Z_1$. Thus $R=\{0,1\}$ suffices. If $\lambda\ne0$ the sign of the mechanical mismatch can depend on spin 1. With a static exterior $H_b=0$ the gaps are $1\pm 2\lambda$. For the quantum exterior, $H_b$ does not commute with the coupling. It cannot be treated as a lottery over fixed classical neighbors.

Nevertheless $U_b=\prod_{i=1}^{L-1}X_i$ preserves $H_b$ and changes the sign of $Z_1$. The two blocks of $H$ at spin 0 are $H_b+\lambda Z_1$ and $1+H_b-\lambda Z_1$. Their Gibbs traces have ratio $e^{-\beta}$. Off-diagonal blocks vanish. Thus $\rho_0=\operatorname{diag}(1,c)/(1+c)$ **for all $\beta$ and every $\lambda$**. The one-site equation is blind even with exact data. This supplies an interacting version of the hidden pairing in [33C](mirror.md). At $\lambda=0$ the one-site region already contains the whole commutator, and the gap is fixed.

Stationarity alone also fails. Keep the true Hamiltonian with $\lambda=.35$ and prepare $\operatorname{diag}(1,c)/(1+c)$ on spin 0 tensored with a maximally mixed exterior. This state commutes with $H$ and is full rank. It passes even the full residual test but $\|[H,T]-T\|_{\rm op}=.7$. It is not a Gibbs state of the true Hamiltonian. See [broken preparations](local-broken.csv). At $\beta=0$ even an actual Gibbs state is maximally mixed and all gaps are invisible.

## Independent calculations

The [solver](local.py) forms $\rho$ by matrix exponential and traces it down to one and two spins. Separately it diagonalizes $H$, rotates $T$ and sums the exact spectral weights for the cost and the bad-gap fraction. It compares the two-spin result to the full swap **outcome matrices on two copies of the region**, and to a basis rotation by $\exp(.37 i X\otimes Y)$ applied to the marginal and operator together. A rotation of the state alone would change the experiment. The [135 deterministic cases](local-data.csv) include two through six spins, three couplings, three temperatures and three exteriors. The held-out complex one adds $.08 i_{\rm site}Y_i+.13 Z_i$ at each exterior site $i$ with $i_{\rm site}$ the integer site number, and $.24 X_iY_{i+1}$ on exterior bonds. It breaks spin-flip symmetry but leaves the support of the commutator unchanged. Empty exteriors check the exact purity factor $2^{-(L-2)}$. Spectral cost, swap score and basis comparisons pass $10^{-10}$.

The primary six-spin comparison uses $c=.25$, $\lambda=.35$ versus zero, three independent batches of $2^{22}$ pairs, 0.0005 total bias, threshold .004 and seed 3305001. The [synthetic records](local-test.csv) retain sign and failure counts. The one-sided Hoeffding bounds are $1.27\times10^{-9}$ for false rejection and $4.73\times10^{-82}$ for missing the specified .35 alternative. The .05 control has no useful miss guarantee. These are sampling limits given verified systematic bounds. The experiment would have to preserve or freeze the thermal marginal during local control, prepare independent copies, and distinguish the two success maps and swap subspaces. Unknown direct couplings, uncontrolled bath memory, or incorrect temperature can defeat the test.

If the Hamiltonian and operation are fully known, computing $[H,T]$ answers the question without any thermal samples. The value of this criterion lies in the case where the interaction range is known but the coefficients are not.
