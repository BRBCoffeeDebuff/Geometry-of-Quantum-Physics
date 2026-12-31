# 29C · Exact range of the sequential error given a coherent alarm

[Physical reading](coherent.md) · [Screen](coherent-protocol.md) · [Construction](coherent.py) · [Independent optimization](coherent_sdp.py)

## Two experiments and two vectors

Let a clock have integer spectral projections $\Pi_i$ with d distinct occupied levels in the prepared density operator $\rho$. Let the tested positive measurement have effects $F_y\ge0$ summing to identity, indexed by integer reports. Sets of repeated reports can be pooled. A level can be degenerate. Give the probe one fixed branch and one rotating branch as in [29B](clock.md). The unknown measurement acts on the system alone, independently of angle. Define

$$
L=\sum_i \operatorname{Tr}(F_i\Pi_i\rho\Pi_i),\quad
D=1-L,\quad
C=\operatorname{Re}\sum_i\operatorname{Tr}(F_i\Pi_i\rho).
$$

L is the success probability for a **separate** experiment starting with an ideal measurement of the level, then comparing the meter's label with that result. C is the real ordered overlap from the coherent experiment. In that experiment the mean signed output after compensation by the meter's label is

$$
\operatorname{Re}\sum_y e^{iy\theta}\operatorname{Tr}(F_y e^{-i\theta N}\rho).
$$

This is twice the real off-diagonal of the corrected qubit. Integrating over a full turn leaves only $y=i$. Thus the alarm probability is $p=(1-C)/2$. For a finite spectrum an equally spaced grid longer than the largest absolute label difference suffices. In infinite dimension use the isometry below to justify integration in norm on the state. No absolute summability of all off-diagonal matrix entries is required.

Purify the state to a vector $\psi$, letting every operator act trivially on the purifying system. Embed the vectors into a direct sum of outcome spaces by $Vv=(\sqrt{F_y}v)_y$. Completeness makes V an isometry. Write $P_i$ for coordinate projection on outcome i. Set

$$
w_i=V\Pi_i\psi,\quad u_i=P_i w_i,\quad w=\sum_iw_i,\quad u=\sum_i u_i.
$$

The $w_i$ are mutually orthogonal and so are the $u_i$, with $\|w\|=1$, $\|u\|^2=L$ and $C=\operatorname{Re}\langle w,u\rangle$. For infinite support the compensated vector has the same norm 1 at every angle since it is obtained by two unitaries and V. Integrating component by component against test vectors with finitely many output labels picks out u. Density and the uniform norm bound extend this to every test vector.

## Range theorem

Put $z=\sqrt{1-D}$. The exact range for **at most** d supported input levels with the stated output alphabet is given below when d is the declared set size. The examples attain it with all d occupied. In the restricted case the labels must be among the d declared clock values, including reports of arbitrarily small probability.

| Labels permitted | Exact conditions |
|---|---|
| d = 1, only that label | $D=0,\ C=1$ |
| d = 1, other reports possible | $C=L$ |
| d = 2, only those two labels | $C=L$ |
| $d\ge3$, labels within the set | $\max(-z,1-dD/2)\le C\le z$ |
| $d\ge2$, extra labels permitted | $\max(-z,dz^2-(d-1)z)\le C\le z$ |

To infer D at a given alarm rate, intersect the row with $C=1-2p$. In the three-or-more-label restricted case this reads

$$
4p/d\le D\le4p(1-p).
$$

An empty interval refutes the specified domain. With extra labels, keep the additional constraint $dz^2-(d-1)z\le1-2p$ and $z\ge|1-2p|$. In particular the two-level case with extra labels cannot be treated by taking just one root of the quadratic.

**First bound.** Cauchy–Schwarz gives $|C|\le z$. When all labels are within the d values,

$$
4p=D+\|w-u\|^2,\qquad
\|w-u\|^2=\sum_i\left\|\sum_{j\ne i}P_i w_j\right\|^2\le(d-1)D.
$$

The sum of the squared norms of the individual wrong terms is D by orthogonality of the output projectors. For two labels each inner sum contains just one term, giving equality. For one occupied level $w=w_1$ and $C=L$ even with extras.

**Extra-label bound.** From the diagonal contractions $\langle w_i,u_i\rangle=\|u_i\|^2$, centering both sets at their means gives

$$
\operatorname{Re}\sum_i\langle w_i-w/d,\ u_i-u/d\rangle=L-C/d .
$$

The sums of the centered squared lengths are $1-1/d$ and $(1-1/d)L$. Cauchy–Schwarz on these two lists gives $|dL-C|\le(d-1)z$. This is the lower bound stated. Its upper side follows already from $C\le z$ for $d\ge2$. Centering is needed because the meter may send amplitude to a report outside the d input levels.

## Attaining every boundary

Use the uniform coherent state $s=(1,\ldots,1)/\sqrt d$ on d levels. Put $J=ss^\dagger$. A real matrix B defines one rank-one positive effect per row by taking the outer product of the row with itself. When $B^\dagger B\le I$, allocate the remaining positive effect as specified. A common diagonal a and common row sum b give $L=a^2$ and $C=ab$ if the additional effects do not contribute to those quantities.

1. **Restricted lower edge with $z\ge(d-2)/d$.** Randomize between ordinary basis readout and the rows of the reflection $I-2J$. The latter gives $D=4(d-1)/d^2$ and $C=1-dD/2$. Linearity supplies every intervening point. For d = 2 this covers the full line. For d = 1 random mislabeling suffices when another label exists.
2. **Extra-label lower edge with $z\ge(d-2)/d$.** Take $B=I-d(1-z)J$. The eigenvalues are 1 on the complement of s and $dz-(d-1)$ on s. Allocate $I-B^\dagger B$ to one extra label. Thus $C=z(dz-(d-1))$.
3. **Upper edge and remaining lower arc.** Set $c=z$ or, for $z\le(d-2)/d$, $c=-z$. Write $B=J+t(I-J)$, $t=(dc-1)/(d-1)$. Then $|t|\le1$, the diagonal is c and the row sum is one. The residual is $(1-t^2)(I-J)$. An extra label can take it all. Without that label and for $d\ge3$, use
$$
 I-J=\frac1d\sum_{i<j}(e_i-e_j)(e_i-e_j)^\dagger .
$$
Assign each pair term, including its coefficient, to a label different from both endpoints. It vanishes on s and on the assigned basis vector. It changes neither L nor C. This gives both signed arcs even for even d.

The linear pieces meet the lower arc at $z=(d-2)/d$. Mixing the minimizing and maximizing effects at the same D leaves L fixed and sweeps the entire interval. A classical choice of measurement independent of the probe is allowed. The bounds depend only on d. Additional knowledge of the state or of the instrument can tighten them.

## No finite dimension promise

The inequality $D\le4p(1-p)$ holds for countably many levels. Zero alarms imply perfect sequential agreement. Conversely if $D=0$, every wrong projection has zero norm, whence $w=u$ and $p=0$. An alarm probability of one is impossible. At any fixed $0<p<1$, increasing finite d gives examples with $D=4p/d$ arbitrarily small, so there is no positive dimension-free lower bound. The upper bound can be attained at some sufficiently large finite d.

This geometry concerns the order in which measurements are compared. It does not provide a probability distribution over unmeasured energy histories on a coherent state.
