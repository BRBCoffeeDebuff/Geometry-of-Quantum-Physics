# A double reading measures the remaining variance

[Reader](fouronly.md) · [Checks](fouronly-check.md) · [Screen and protocol](fouronly-protocol.md)

## 1. Exact premises

Use [58A](wholeframe-proof.md) in precisely four dimensions with no extension to extra modes. Full rank is two, all bases available, total two, readings nonnegative, exact darkness off the full plane, joint laws unchanged on every common list. Here grant the **complete** regular tetrahedral calibration. Exactly two meters read one, the others zero, and all six pairs have probability $1/6$. We require these rates in this note. The probability of an atom such as a reading of two always refers to the theoretical distribution of a calibrated linear meter.

Let $n_i$ be the four globe directions $(\pm1,\pm1,\pm1)/\sqrt3$ with positive product of signs. In [57Z §3](noiseshape-proof.md) the initial means fix $s=0$. The measured covariance of the transformed $Z$ is $I$ because each of the six patterns gives a signed Cartesian vector of length $\sqrt3$. The variance formula there gives
$$
Q_{11}=Q_{22}=Q_{33}=1-c_0=:t,\qquad t\ge0.
$$
Thus measuring any of the three principal axes gives the same aligned variance $t$. If $t=0$, positivity forces $Q=0$ and all the full inputs are steady at one. [57U](onecalibration-proof.md) then gives the entire determinant law. Conversely that law has $t=0$. The question is whether $t>0$ is consistent.

## 2. Rotate only two original meters

Select outputs $i,j$ and keep $k,l$ fixed. The total $S$ on the first pair is $2-X_k-X_l$, taking values $0,1,2$ with probabilities $1/6,2/3,1/6$. For every unit $w$ in the rotated plane,
$$
X_w\in[0,1]\cup\{2\}\quad\text{almost surely}.
$$

Indeed in the event $X_w>1$ both $k,l$ must give zero. On $w^\perp$ the positive frame function $x\mapsto E[1_{\{X_w>1\}}X_x]$ has sum $E[1_{\{X_w>1\}}(2-X_w)]$. This uses conservation and pair consistency. By Gleason its operator annihilates $k,l$ as well as the empty rays in $w^\perp$. The projections of $k,l$ span the full plane. Subtracting a combination of them from any vector in $w^\perp$ leaves an empty vector. Thus the operator vanishes, proving the claim. In particular when $S=2$ the two rotated readings must be $(2,0),(1,1)$ or $(0,2)$. This conclusion holds also when the second pair is subsequently rotated because the first pair law is unchanged.

## 3. Diagonalize both pairs and compare their sums

Let $E$ project onto the first pair of detector rays. The compression of $E$ to the full plane is $(A_i+A_j)/2$, with $A_i$ the unit projected ray projectors. Its eigenvalues are
$$
p=\tfrac12(1+1/\sqrt3),\quad 1-p.
$$

The eigenvectors $a,b$ are antipodal on the Cartesian axis through the midpoint of $n_i,n_j$. Inside the first pair use the orthonormal rays along $Ea,Eb$, and inside the second those along $(I-E)a,(I-E)b$. Label the respective readings $H,J,K,F$. These rays are orthogonal by the eigendecomposition. The first rotation uses equal mixing with the relative phase chosen so that the projected vectors add constructively at $H$. Its weight is $p$. $H$ and $K$ project onto $a$, with weights $p,1-p$. $J,F$ project onto $b$, with weights $1-p,p$.

Put $Y=H+K$. Its law is that of $X_a$ by replacing that pair by $a$ and an empty ray, keeping the other two outputs. We need the conditional means
$$
E[H\mid Y]=pY,\qquad E[J\mid Y]=(1-p)(2-Y).
$$

For the first, replace $J,F$ by the full $b$ and a blank. The joint law of $H,K$ stays unchanged, and $Y=2-X_b$. For any event defined by $X_b$ the other weighted means are a positive frame function on the three-dimensional complement of $b$. Its operator vanishes on the two empty directions and hence is proportional to the projector onto $a$. The frame sum fixes the proportionality, giving the first identity. Interchange the roles for the second, using the unchanged joint law of $J,F$ and $Y=2-J-F$. These are two inferences about distributions in one setting, with no joint law of incompatible measurements.

Now $S=H+J$ and
$$
E[S\mid Y]=1+(2p-1)(Y-1).
$$
On $S=0$ or $2$ the separate readings are integers by §2, so $Y$ is integer. Thus wherever $Y$ is noninteger, $S$ must equal one. The displayed conditional mean then forces $Y=1$, a contradiction. Hence $Y$ takes only $0,1,2$. With mean one and variance $t$, its two extreme probabilities are $t/2$ each.

On $Y=2$, $J=F=0$ and $S$ is either one or two. The conditional mean gives $\Pr(S=2\mid Y=2)=2p-1$ when this event has positive probability. The simultaneous event $S=Y=2$ is exactly $H=2$. Consequently
$$
\boxed{\Pr(H=2)=t/(2\sqrt3).}
$$
The formula includes $t=0$ by inclusion. Only the first pair needs to be physically rotated to measure this rate. In particular one additional zero double rate fixes the law. All this follows without assuming the sources of [58A's conventional comparison](wholeframe-proof.md).

## 4. Small turns and a sufficient regularity premise

For an ordered pair choose the phases to make its mutual projected inner product positive. Rotate the two rays by angle $\theta$ so the first brightens for $\theta>0$. Their weights are $p_\theta=(1+\delta)/2,1-p_\theta$ with $\delta=\sin(2\theta)/\sqrt3$. Average over the twelve ordered pairs. This averaging is a physical randomization of the test. It also implements tetrahedral symmetrization of the moment formulas. The proper rotations permute the twelve ordered edges transitively. They are implemented on the occupied plane by qubit rotations and lift to the four-mode space by permuting the original rays up to phases, since the projected columns have identical Gram matrices after rephasing. Their action averages $Q$ to $tI$ and $g$ to zero. No symmetry of the original unknown law is assumed.

With $Z,W$ the rotated readings, 57Z gives $E[Z(Z-1)]=t p_\theta(2p_\theta-1)$ in the average, and the complementary expression for $W$. On $S=1$ the two terms coincide trial by trial. On $S=0$ both vanish, and on $S=2$ their difference is twice the difference of double indicators. Therefore
$$
\overline{\Pr}(Z=2)-\overline{\Pr}(W=2)=\tfrac12t\delta.
$$
The combined double rate must be at least $t|\sin(2\theta)|/(2\sqrt3)$. Individual rates are not fixed by this identity.

One sufficient **extra assumption** is two-sided differentiability at zero of the bounded statistic
$$
F(\theta)=E[Z^2(1-Z)^2+W^2(1-W)^2]
$$
averaged over the ordered pairs. Since $F\ge0$ and $F(0)=0$, differentiability forces $F=o(|\theta|)$. Each double contributes four, so the lower bound forces $t=0$. A finite local speed in Hellinger distance suffices too. In the convention $H^2=\int(\sqrt{dP}-\sqrt{dQ})^2$, the newly possible double event alone contributes its probability to the squared distance from the reference. A finite speed gives $O(\theta^2)$ for that quantity.

Regularity does not follow merely from continuity. A differentiable finite-dimensional unitary acting on a fixed state followed by a fixed bounded readout statistic does satisfy the differentiability premise, by differentiating the expectation. That invokes a physical model for changing the apparatus.

## 5. A limited alternative and what remains open

The [constructed family](fouronly-check.md) passes the complete original calibration, all phase-matched single-pair turns tested and the necessary moment formulas there with $t>0$. It has a cusp in a bounded fourth-order statistic. We have no proof that it extends to all bases. We therefore have neither established nor disproved the single-setting statement in exactly four modes from the original assumptions alone. The extra setting and the regularity implication are separate conditional results.
