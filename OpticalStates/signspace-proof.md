# Error as a distance to classical sign correlations

[Reader](signspace.md) · [Checks](signspace-check.md) · [Literature and protocol](signspace-protocol.md)

## Statement

In a finite-dimensional one-photon space let $R$ be a normalized reference orthogonal to signal span $V$. Write $U$ for the matrix of unit direction columns $u_i$ spanning $V$, $G=U^\dagger U$, $\Pi=\operatorname{diag}(\pi_i)$ for strictly positive probabilities summing to one. Use the two pure states $(R\pm u_i)/\sqrt2$ with prior $\pi_i/2$ each. Any classical record before disclosure of $i$ can be coarsened into a list $s$ of one sign per question. Randomized decisions can be sampled in advance. Allow any measurement and no later quantum storage.

Define
$$A=\sqrt\Pi G\sqrt\Pi,\qquad
C_q=\sqrt\Pi\left(\sum_s q_s ss^T\right)\sqrt\Pi$$
for probability vectors $q$. Both have unit trace. Write $f(A,C)=\operatorname{Tr}\sqrt{\sqrt A C\sqrt A}$ for root fidelity and $d_B^2=2-2f$ for squared Bures distance. Then
$$1-P_{\rm best}=\tfrac14\min_q d_B^2(A,C_q).$$
The unweighted comparison set is the sign correlation polytope, an affine form of the cut polytope. A perfect receiver exists iff $G$ itself belongs to it. This includes linearly dependent directions. A real-part test is insufficient.

## Constructive proof and upper bound

Put $d_s=U\Pi s$, $Q=\sum q_s d_s d_s^\dagger$. The nonzero spectra of $Q$ and $\sqrt A C_q\sqrt A$ agree. Indeed $Q=(U\sqrt\Pi)C_q(U\sqrt\Pi)^\dagger$ and use the polar decomposition of $U\sqrt\Pi$. Maximize $t=\operatorname{Tr}\sqrt Q$ over $q$, which is equivalent to the stated minimization. Symmetrize opposite lists at no cost.

An optimum exists by compactness and is nonsingular on $V$. Uniform signs give $Q_0=U\Pi^2U^\dagger>0$ there. If $Q$ had a zero eigenvalue, mixing in $\epsilon Q_0$ raises at least one zero contribution by order $\sqrt\epsilon$, while the positive ones remain at least $\sqrt{1-\epsilon}$ times their original values by eigenvalue monotonicity. Thus write $H=\sqrt Q>0$. Differentiating toward each point mass gives
$$d_s^\dagger H^{-1}d_s\le t,$$
since the derivative of the trace of the square root is $\operatorname{Tr}(H^{-1}\delta Q)/2$.

On $\mathbb C R\oplus V$ let $M=\operatorname{diag}(1,U\Pi U^\dagger)$. The probability payoff matrix for announcing $s$ is
$$W_s=\tfrac14\left[M+\begin{pmatrix}0&d_s^\dagger\\d_s&0\end{pmatrix}\right].$$
Indeed it sums the matching input projectors with priors. The matrix $Y=(M+\operatorname{diag}(t,H))/4$ dominates all $W_s$ by the Schur complement. For effects $E_s$ summing to identity the score is at most $\operatorname{Tr}Y=(1+t)/2$.

Use effects $E_s=q_s v_s v_s^\dagger$ where $v_s=R+H^{-1}d_s$. Opposite signs cancel cross terms. The signal block sums to $H^{-1}QH^{-1}=I_V$. The score is $1/2+\sum_s q_s d_s^\dagger H^{-1}d_s/2=(1+t)/2$. The rows $\sqrt{q_s}\,v_s^\dagger$ give an isometry, extendible with vacuum ports to a passive unitary and single-photon counting. The law $q$ is a design weight, not necessarily the observed port distribution for the source. This proves the formula. Fidelity one requires equality of the two normalized matrices by the [factor-distance identity](signspace-protocol.md), extended to the boundary by continuity.

## Three arrows

Orient the three coplanar arrows so $\sum u_i=0$ and take equal weights. Then $d_s$ is zero or $\pm2u_i/3$. Thus $t\le\sqrt{2\operatorname{Tr}Q}\le2\sqrt2/3$. Equal weights on the six nonconstant lists give $Q=(2/9)I$ on the plane. The optimum is $(1+2\sqrt2/3)/2$. Perfect agreement would require $\mathbb E(\sum s_i)^2=0$, impossible. Flipping an axis and its answer together changes no score.

For two complex directions $1,i$ in one mode the real Gram matrix is identity but $|d_s|=1/\sqrt2$ at equal weights. The actual success is $(1+1/\sqrt2)/2$. Replacing the directions by orthogonal real modes changes the answer to one.
