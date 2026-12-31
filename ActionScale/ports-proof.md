# 33W · A joint law from delay and smoothing at two outputs

[Explanation](ports.md) · [Prior work and comparison](ports-protocol.md) · [Total-energy lemma](spectrum-proof.md)

## 1. Assumptions

Let $x_1,x_2$ be two real time histories as in [33U](height-proof.md), or individual rotating modes of positive frequencies. Write $Q_i(u),C_i(u),v_i(u)$ for their squared norm, mean wave energy in action units and speed at smoothing depth $u$. Prepare pure rays at the independently smoothed labels $(e^{-uA_1}x_1,e^{-vA_2}x_2)$ and their independent time shifts. Require the following.

* The two delay generators $H_i$ are nonnegative self-adjoint with strongly commuting spectral measures. They implement the specified independent shifts. The physical clock for both is $H_1+H_2$ and the readout is their joint spectral measure. This gives simultaneous energy observables without assuming a tensor product of independent prepared states.
* Along the common path $(w,w)$ the two 33U speed bounds hold for simultaneous delay and common smoothing with squared limit $v_1(w)^2+v_2(w)^2$. The end ray has energy zero in both.
* From each such point, the bounds also hold for shifting and smoothing just one output farther, in either choice of port, with squared limit $v_i(w+r)^2$ at additional depth $r$. The endpoint ray as $r\to\infty$ lies in $\ker H_i$. This last condition assigns no residual energy to an empty branch even with the other present. Mere invariance of its ray under delays would allow a nonzero eigenvalue.
* The original mean of the sum is $C_1(0)+C_2(0)$, with one common unit of action. No marginal equality is imposed separately.

These conditions concern a prescribed family of physical preparations. A label-dependent operation on unknown quantum states is unnecessary. The local speed bounds at altered inputs are significant experimental assumptions.

## 2. Conclusion and proof

Define $L(s,t)=\langle e^{-sH_1-tH_2}\rangle$ at the original input. Then
$$
L(s,t)=\exp[Q_1(s/2)-Q_1(0)+Q_2(t/2)-Q_2(0)].
\tag{1}
$$
The measured energies are independent, each with the compound-Poisson law of [33V](spectrum-proof.md).

Apply [33U](height-proof.md#2-result) first on the common path. At every $w$,
$$
E_1(w,w)+E_2(w,w)=C_1(w)+C_2(w).
$$
The single-output paths starting there give $E_i(w,w)\le C_i(w)$. The two nonnegative shortfalls sum to zero, so both bounds saturate there. The single-output endpoint can be any ray in the corresponding zero subspace. Uniqueness is unnecessary.

Suppose $s\ge t$. First smooth both by $w=t/2$. The state there is proportional to $e^{-w(H_1+H_2)}\psi$ by the [33V derivation](spectrum-proof.md#2-derivation), with squared unnormalized norm
$$
L(t,t)=\exp[Q_1(w)+Q_2(w)-Q_1(0)-Q_2(0)].
$$
Now the saturated first-output path gives expectation $\exp[Q_1(s/2)-Q_1(w)]$ for $e^{-(s-t)H_1}$ in this state. By strong commutation this expectation equals $L(s,t)/L(t,t)$. Multiply and exchange roles for $s<t$. This proves (1). At positive integer multiples of a chosen time the transform gives all joint polynomial moments of $(e^{-s_*Y_1},e^{-s_*Y_2})$ on a compact square. Density of polynomials gives the product distribution.

### More than two outputs

A sufficient extra premise is the same speed and empty-subset endpoint condition for every nonempty subset of outputs after arbitrary partial filtering. From saturation for the full set, individual inequalities imply equality for every member. For any selected subset the sum of its means is then saturated. Move that subset together. Equality persists for the subset sum and again individually within it. For any requested transform parameters sort them and advance all ports to the least half-parameter, then only the remaining ports to the next half-parameter, continuing until none remain. At each step the conditional transform contributes the sum of the corresponding $Q_i$ differences in its exponent. They telescope to $\sum_i[Q_i(s_i/2)-Q_i(0)]$. Commuting spectral measures give the product law as above. This argument uses no unproved extension from binary data alone.

## 3. Conditional allocation at equal frequency

For two unit-frequency modes $Q_i(u)=\lambda_i e^{-2u}$. Both energies in the selected units are Poisson with means $\lambda_i$. More generally divide the energies by the common frequency to get those integers. Conditional on a total of one, the probability that the first receives it is $\lambda_1/(\lambda_1+\lambda_2)$, by dividing the probability of $(1,0)$ by the sum of the two single-unit probabilities. A splitter with squared gains .7 and .3 and total mean two **supplies** the values 1.4 and .6. The result is .7.

The total equals one only with probability $2e^{-2}$ in this example. Total zero has probability $e^{-2}$ and higher totals $1-3e^{-2}$. In fact $\lambda e^{-\lambda}\le1/e$ for any Poisson input, with equality at mean one. This family cannot by itself produce a unit every time. The ratio is a conditional allocation, not a deterministic selection law. Conditioning on one unit *measured after loss* changes the question.

## 4. A pure control that preserves three full distributions

Let $P$ be the independent reference table with rows $i$ for port one and columns $j$ for port two, $i,j\ge0$. On the first three rows and columns add $.02 S$ where
$$
S=\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix}.
$$
All resulting probabilities are nonnegative by the [six affected cells](ports-data.csv). Row, column and fixed-total sums are unchanged. Equivalently the alternative probability generating function is
$$
G(x,y)=e^{1.4(x-1)+.6(y-1)}+.02(y-x)(1-x)(1-y).
$$
Its perturbation vanishes at $(x,1),(1,y),(x,x)$. This is the classical [discrete tomography construction](ports-protocol.md). Six is minimal for a nonzero finite change. Row and column cancellations require at least two entries on every used row and column. With fewer than six there could be at most two of each. A $2\times2$ rectangle has a unique smallest sum and cannot cancel on that line. The perturbation changes the conditional first-port probability at total one to $.7-.02/(2e^{-2})=.62610944$.

Prepare amplitudes $\sqrt{P_{ij}+.02S_{ij}}$ in orthogonal joint energy kets with eigenvalues $(i,j)$, extending $S$ by zero. Multiply by $e^{-ui-vj}$ and normalize for partial smoothing. Independent phase rotations implement the clocks. Every single-axis scan from the original point **along that axis**, and the entire common scan for the total, agrees with the corresponding reference spectral law for that generator. The altered paths approach the required zero subspaces.

What fails is an individual bound after common filtering. Each individual squared speed equals its tilted variance, for either time or depth. At $u=v=.25$ the first variance is .864725 against a limit of .849143. Indeed for $z=e^{-2u}$ the second mean at common depth exceeds $.6z$ by $.02z(1-z)^2/G(z,z)$, impossible under the second port's full subsequent bounds. The [filtered moments](ports-filter.csv) use direct sums, checked against the polynomial formula. [Tail and consistency checks](ports-cutoff.csv) cap missing mass by the sum of the two Poisson tails, below $10^{-30}$ at 32 levels.

Independence of energy readings does not imply a product state. Changing the phase of the $(1,1)$ coefficient of a product of two nonzero coherent states by $\pi$ changes the rank of the coefficient matrix while leaving every joint energy probability and all the above delay and smoothing speeds intact. Further phase-sensitive measurements are needed.
