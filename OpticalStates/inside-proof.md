# 42F · The sharp concentration threshold for a pair

[Guide](inside.md) · [Prior results](inside-protocol.md) · [Checks](inside-check.md)

## Statement

Take $\mathcal H=L^2(0,\infty)$ with a single incident channel. Let $V$ be zero extension followed by the unitary time transform with phase $e^{-ixt}$, $A=V^*\mathbf 1_I V$ for a bounded time interval $I$, and $B$ multiplication by the indicator of a bounded positive frequency interval $J$. Both have nonzero length. $A$ is a positive contraction. The compression matters because a time cut can create negative frequencies. Set

$$
 H=A+B,\quad h=\|H\|,\quad K=(H\otimes I_d+I_d\otimes H)/2,
 \qquad s_*=(1+h)/2 ,
$$

where $I_d$ is identity. For a normalized density operator $\rho$ on the symmetric square, $\operatorname{Tr}\rho K$ is the sum of the two one-body fractions. This measures separate marginal probabilities and uses no joint time and frequency record.

Let $M$ be a fixed positive compact effect on the symmetric square with zero kernel. For any feasible lower bound $s\le h$,

$$
 \inf_{\rho:\ \operatorname{Tr}\rho K\ge s}\operatorname{Tr}\rho M>0
 \qquad\Longleftrightarrow\qquad s>s_* .
$$

The [single chamber](randtime-proof.md) with fixed positive decay, independent draws from a settings law supporting an open rectangle and a full single input channel has these properties. Its effect is the probability average of positive rank-one effects of trace at most one, so is trace class. Its injectivity uses positive total frequency and bosonic symmetry as in 42B. For [independent split storage](twopoles-proof.md), $M=E\otimes E/2$ restricted to the symmetric subspace. The averaged one-body effect $E$ is trace class and injective, since a one-body null vector would give a product null vector for the single-chamber test with the same law. A fixed finite list of physical stop times in that single chamber need not satisfy the kernel condition.

## Proof

1. The transform between two finite windows $\mathbf1_I VB$ is Hilbert–Schmidt, with squared norm $|I||J|/(2\pi)$. Thus $AB$ and $BA$ are compact. Since $A^2\le A$ and $B^2=B$, $H^2-H\le AB+BA$. For any $\epsilon>0$ the spectral subspace of $H$ above $1+\epsilon$ is finite dimensional. Otherwise the compact right hand side would have expectation at least $\epsilon(1+\epsilon)$ on an orthonormal sequence.
2. Any nonzero normalized band wave has positive time mass inside $I$ by analyticity. Thus $h>1$ and by step 1 the top is an eigenvalue. Equality $h=2$ would require a band wave supported inside $I$ in time, impossible by the same argument. Fix a normalized top vector $f$.
3. The spectral subspace of $K$ above $s_*+\epsilon$ lies in the tensor square of the one-body spectral subspace above $1+2\epsilon$. This follows by diagonalizing the two commuting factors separately and bounding the other entry by $h$. Hence that pair subspace has finite rank. For $s>s_*$ choose $\epsilon=(s-s_*)/2$ and call its projection $P$. Every admissible state has $\operatorname{Tr}\rho P\ge (s-s_*-\epsilon)/(h-s_*-\epsilon)>0$.
4. If the mean of $M$ tends to zero, the weight on every fixed finite-rank projection tends to zero. Indeed let $Q_n$ project onto its first $n$ orthonormal eigenvectors in order of decreasing positive eigenvalue $\mu_n$. Then $\operatorname{Tr}\rho Q_n\le\operatorname{Tr}\rho M/\mu_n$. Injectivity gives $Q_n\to I_d$ strongly, so $\|(I_d-Q_n)P\|\to0$. Approximate $P$ by $Q_n P Q_n$ in norm, first choosing $n$ large and then the mean small. This contradicts step 3. No commutation with $K$ is needed.
5. For the converse choose infinitely many orthonormal $g_j$ in the band orthogonal to $f$. Then $\langle H\rangle_{g_j}\ge1$, tending to one by the compact band-to-window transform. The normalized symmetrizations $(f\otimes g_j+g_j\otimes f)/\sqrt2$ are orthonormal and have concentration at least $s_*$, including at the claimed threshold. Compactness of $M$ sends their expectations to zero. These are pure pairs.

This is a two-particle instance of a spectral edge produced by loss of one constituent. The [prior work](inside-protocol.md) is the source of the general methods. Finite time and frequency windows enter only via compactness and the remaining infinite band subspace. A broadband time effect is outside this compact class. It obeys the simpler inequality $A\otimes A\ge A\otimes I_d+I_d\otimes A-I_d\otimes I_d$.

## An explicit bound for the two chambers

For the wider calibration $I=[-3,3]$, $J=[6,14]$, use the [42E apparatus](twopoles-proof.md) at unit scale. Even with arbitrarily long tails the sum of the two missed fractions is at most $2-s$. The time and pitch margins of the full-plane measurement give

$$
 \delta=2-s+e^{-3}+(2/\pi)\arctan(1/8),\qquad
 p_{\rm split}\ge\tfrac12(2\pi/192)^2[1-2\delta]_+ .
$$

This sufficient inequality loses information compared with the exact existence threshold. For $s=1.80$ it gives .0001831768 per pair. The direct time fraction is at least $s-1$, giving $[2s-3]_+$ before a broadband splitter. The narrow and wide windows describe two different comparisons.
