# 28A · A one-step transfer and the sharp limit of a number readout

[Physical picture](README.md) · [Prior work](protocol.md) · [Instrument and numerical checks](test.md)

## Three levels of description

In [Note 10, §3](../ActionTransfer/README.md), returning a wave to its ray with phase $e^{i\gamma(\delta)}$ gives a classical torque integral $N\gamma'(\delta)$. The uniform angle average is $N$ times the winding. [Note 11](../PhaseLinearity/README.md) gives restrictions making the slope constant. Neither fixes $N$.

For comparison, on an ideal quantum circle take an initial number wave $e^{in\delta}$ in normalized Haar measure. With action operator $-ia\partial_\delta$ the spectrum is $an$ for integer $n$. Multiplication by a differentiable unit phase $u=e^{i\gamma}$ gives probabilities $|\hat u_k|^2$ for changes $ak$. Parseval gives mean $a\int\gamma'\,d\delta/(2\pi)$ and variance $a^2\operatorname{Var}_{\delta}\gamma'$. A single fixed shift occurs precisely for $u=\text{constant}\cdot e^{im\delta}$. This Fourier identity explains why replacing a winding by an individual payment is unwarranted. A uniform angle probability and a quantum number eigenstate are different preparations even though they agree on angle measurements. The circle representation and the scale $a$ are additional hypotheses.

Now allow the intermediary to finish in different columns as in [Note 12, §3](../PhaseRouting/README.md). The rest of this note uses an explicit **nonnegative** finite sector. No self-adjoint angle conjugate to a bounded number is needed. Take $a=\hbar$ for conventional quantum mechanics. We retain the letter to show where the dimensions enter.

## A driven receiver that conserves the total

Use a degenerate three-state column register, a source with levels 0 and 1, and two receivers with spacing $a$ in action and $\omega a$ in energy. Their occupation basis is $|n_0,n_1,n_2\rangle$. Work at total occupation $L\ge1$, starting with one step in the source and $L-1$ shared by the receivers. Define shifts $S_i$ taking one step from the source to receiver $i$ with unit matrix element when the source is full, zero otherwise. Thus $S_1|1,j,L-1-j\rangle=|0,j+1,L-1-j\rangle$. Put $S_0=I$. The two shifts are isometries on the initial sector only. There is no wrapping from the bottom to the top.

Use the real symmetric star $h(s)$ of Note 12 at fixed programmed $X,p$. With $s$ the sweep coordinate, define the forward generator in $i\partial_s=T\mathcal H$ by
$$
 \mathcal H=\sum_{i=0}^2 h_{ii}|i\rangle\langle i|\otimes I+
 \sum_{i=1}^2 h_{i0}\left(|i\rangle\langle0|\otimes S_i+
 |0\rangle\langle i|\otimes S_i^\dagger\right).
$$
The direction agrees with the original phase $e^{i(y_i-x)}$. In a bilateral angle representation the factor raises $I_i$ and lowers $I_0$. Here the shifts are defined directly. Every term conserves total action and free energy. In physical time the interaction is $a T(ds/dt)\mathcal H$. Pulses are prescribed and can be smoothly switched off at both ends by reparametrization. The explicit control and any hardware supplying it are outside the model. There is no derivation of a free reset. A rigid rotor with energy proportional to angular momentum squared would require a separate resonance analysis.

Let $U$ solve the bare column equation and $u_i=U_{i0}$, $q_i=|u_i|^2$. Starting in column 0 with charge state $\psi$, the final forward state is exactly
$$
 \sum_{i=0}^2 u_i |i\rangle S_i|\psi\rangle .
$$
Indeed the three orthogonal vectors $|i\rangle S_i|\psi\rangle$ span an invariant subspace with matrix $h$. Linearity covers every superposition. Mixing gives the result for a density matrix. The factorization would fail for occupation-dependent matrix elements. For a known initial number configuration, measuring the three final occupations gives

| Event | Probability | Source change | Receiver changes |
|---|---:|---:|---:|
| Center | $q_0$ | 0 | $(0,0)$ |
| Port 1 | $q_1$ | $-a$ | $(a,0)$ |
| Port 2 | $q_2$ | $-a$ | $(0,a)$ |

There is no simultaneous double gain. For an arbitrary starting receiver state the **means** are still $a q_i$ because the column states are orthogonal and $S_i$ raises the relevant number by exactly one. The received *changes* in the table are two-time number statistics or conditional shifts tagged by column. Measuring initial occupations on a coherent input would change its later interference. No unmeasured differences have been assigned simultaneous definite values.

## Reset and visibility

Apply a known phase $\alpha$ to column 1 and then the column-only $U^\dagger$. This phase is equivalent to a relative phase on the shifted branches. The unnormalized amplitude operator in the center is
$$
 R=q_0 I+e^{i\alpha}q_1 S_1+q_2 S_2 .
$$
Write the initial receiver density matrix $\rho$ in order of increasing first occupation $j=0,\ldots,L-1$. The unchanged source is orthogonal to a debited source. Thus the return probability is
$$
 C(\alpha)=q_0^2+q_1^2+q_2^2+2q_1 q_2\operatorname{Re}(e^{i\alpha}c),\qquad
 c=\sum_{j=0}^{L-2}\rho_{j,j+1}.
$$
Here $S_2^\dagger S_1$ shifts $j$ to $j+1$ on the common support. The normalized overlap $V=|c|$ is the return fringe contrast in the balanced complete-transfer case. Generally the peak-to-trough swing is $4q_1q_2 V$. Neither visibility nor a column return equals a full reset. Column-only operations leave the reduced occupation state unchanged. A literal inverse of the entire forward evolution, with the extra scan phase off, restores all registers and removes all deposits.

The loss of the $q_0$ cross terms is important. The source is in a number state in this comparison. The classical prescribed-offset return $|q_0+\sum_i q_i e^{i\delta_i}|^2$ cannot be carried over unchanged. Recovering those cross terms requires coherence across source occupations.

## The sharp counting limit

On a forward run use the two final occupations to guess the active port, under equal priors. The conditional distributions of the first occupation $k$ are $p_{k-1}$ and $p_k$, where $p_j=\rho_{jj}$ and $p$ is zero outside $0,\ldots,L-1$. The optimal success probability is $(1+D)/2$ with
$$
 D=\tfrac12\sum_{k=0}^{L}|p_{k-1}-p_k|,\qquad
 V\le\sum_{j=0}^{L-2}\sqrt{p_jp_{j+1}} .
$$
The second inequality follows from positivity. Real nonnegative pure amplitudes attain it. The unrestricted inequality $D^2+V^2\le1$ follows by factoring each difference of squares and applying Cauchy–Schwarz. In unrestricted optimal **coherent** discrimination of two pure states at equal priors, $D_{\rm coh}=\sqrt{1-V^2}$ from the two eigenvalues of the difference of their rank-one projectors. The number readout is a restriction.

**Claim.** For every $\lambda\ge0$ the sharp finite occupation bound is
$$
 \boxed{\max_\rho (D+\lambda V)=
 \lambda_{\max}\left(e_m e_m^t+\frac{\lambda}{2}A_L\right),}
$$
where $A_L$ is the adjacency matrix of the path on $L$ sites and $m$ either central site in one-based indexing. A normalized positive top eigenvector gives the optimal initial amplitudes for $\lambda>0$. The maximum of $V$ alone is $\cos(\pi/(L+1))$, attained by the standard discrete sine state. In particular, for $L=2$ the bound is $(1+\sqrt{1+\lambda^2})/2$. At $\lambda=1$ the three-site ceiling is $(1+\sqrt3)/2$.

### Proof that no disjoint decision regions do better

Let $x_i=\sqrt{p_{i-1}}$ for $1\le i\le L$ and $x_0=x_{L+1}=0$. Write $c_0=\lambda/2$ in this proof. Each sign choice in the absolute values gives a real symmetric tridiagonal matrix
$$
 M(\sigma)=c_0 A_L+\operatorname{diag}\big((\sigma_i-\sigma_{i+1})/2\big)_{i=1}^L,
 \qquad \sigma_i=\pm1 .
$$
The two exterior decisions can be fixed as $\sigma_1=+1,\sigma_{L+1}=-1$. Maximizing $x^tM x$ over unit nonnegative $x$ gives its largest eigenvalue, since absolute values can only improve the cross terms. A rule that changes sign once adds a unit diagonal at the switch site. A rule with several switches can collect several peaks. For instance $p=(1/2,0,1/2)$ gives $D=1$ although its peak is $1/2$.

**First reduce to one switch.** For $\lambda=0$ the statement follows from $D\le1$. Otherwise take a trial energy $E$ strictly larger than every one-switch top eigenvalue. Test $EI-M$ by scalar elimination. Denote the smallest possible pivot at site $i$ conditional on the outgoing sign $\sigma_{i+1}=v$ by $t_i+v/2$. While earlier pivots are positive the recursion is
$$
 t_1=E-\tfrac12,\qquad
 t_{i+1}=E-\max_{u=\pm1}\left(\frac u2+\frac{c_0^2}{t_i+u/2}\right).
$$
This follows by subtracting the squared off-diagonal divided by the previous pivot. The smallest previous pivot is worst for each fixed incoming sign. Since $t_i>1/2$ while both pivots are positive, the maximizing sign is plus precisely when $t_i^2-1/4\ge c_0^2$, choosing plus at equality. The map on the right is increasing in $t_i$ and $t_2<t_1$ whenever this step is needed. Hence the maximizing signs start with a possibly empty string of pluses and can change to minus only once. The choices determining each prefix are independent of the outgoing sign.

If a first nonpositive pivot existed, the smallest one there would have outgoing sign minus. Trace back its minimizing prefix. Including the initial plus and appending only minuses gives a one-switch rule already failing positive definiteness, contrary to the choice of $E$. Thus all matrices have top eigenvalue below this $E$. Taking $E$ down to the best one-switch value proves the reduction.

**Then center the switch.** For $E$ above the bare path spectrum let $P_n=\det(EI-c_0 A_n)$, $P_0=1$, $P_{-1}=0$. The diagonal Green function at $k$ is $P_{k-1}P_{L-k}/P_L$. The unit diagonal perturbation reaches eigenvalue $E$ when this entry equals one. Each entry decreases strictly with $E$. The recurrence $P_n=EP_{n-1}-c_0^2P_{n-2}$ gives, for $k\le L/2$,
$$
 P_kP_{L-k-1}-P_{k-1}P_{L-k}=c_0^{2k}P_{L-2k-1}\ge0.
$$
All smaller-path determinants are positive in this range of $E$. By reflection the central entry is largest. For $\lambda>0$ the top perturbed eigenvalue lies above the bare one by the positive top eigenvector of the path. This proves the claim, including ties for even length. The remaining $L=1$ case is immediate.

The top eigenvector varies continuously for $\lambda>0$ and tends to the central basis vector at zero and the sine state at infinity. Its overlap $V$ consequently covers the whole feasible range, and each supported point is optimal at that overlap. This proves the upper curve for $D$ at fixed $V$, without a convexity assumption about the attainable pairs.
