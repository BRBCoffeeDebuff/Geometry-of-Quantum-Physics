# 37N · A renewal bound inside the wave comparison geometry

[Explanation](symbol.md) · [Screen](symbol-protocol.md) · [Checks](symbol-check.md) · [Derivation of the radial kernel](../OutcomeGeometry/labels-proof.md)

## Claim and scope

Use a single complex wave amplitude $z$, with dimensionless strength $t=|z|^2$ in calibrated action units. Let $Y_z$ be a finite nonnegative random variable, in a fixed meter unit. For every $z$ require

$$
P(Y_z=0)=e^{-t},\qquad Y_z\overset{d}=Y_{z/\sqrt2}^{(1)}+Y_{z/\sqrt2}^{(2)}
$$

with independent copies and matched phases. Equality is in distribution. The power convention conserves $t$. No equality of sample paths is required.

Assume unit vectors $W(z)$ of a real inner product space with paired comparisons $\langle W(z),W(w)\rangle=e^{-|z-w|^2}$. This is a **probability** inner product. For just one $d>0$, suppose

$$
P(Y_z=d)=\langle R,W(z)\rangle=h(t),\qquad \|R\|=1 .
$$

If $R$ lies in the closed span of the waves, then for one integer $k\ge1$ and **every** $z$,

$$
Y_z\overset{d}=\frac d k\,\mathrm{Poisson}(t).
$$

Every such law works. Alternatively, drop the vector assumptions entirely, retain the phase-independent probability $h$ and require it to be real analytic at zero. Then $h(1)\le1/e$, with equality forcing the same conclusion with $k=1$. We do not require the rest of the law to be radial or analytic. These claims concern ordinary waves. There is no assumed quantum instrument, state extension to other sources, completeness of a family of sharp tests or quantized energy operator.

## 1. Faint pieces determine a positive jump law

Fix $z\ne0$, $M=2^m$, $x=t/M$. A decomposition into $M$ independent pieces follows by iteration. Write $\Phi(u)=E e^{-uY_z}$ for $u\ge0$, in reciprocal meter units. The Laplace transform of a piece is the positive root $\Phi(u)^{1/M}$. Conditional on the piece being nonzero its transform is

$$
L_m(u)=\frac{\Phi(u)^{1/M}-e^{-x}}{1-e^{-x}}
\longrightarrow L(u)=1+\frac{\log\Phi(u)}t .
$$

The conditional laws are tight. Their tail above $A$ times $M(1-e^{-x})e^{-(M-1)x}$ is at most $P(Y_z>A)$ by considering exactly one positive piece. The prefactor tends to $t e^{-t}>0$. Any weak limit on the closed positive half-line has transform $L$ and is unique. Since $\Phi(\infty)=e^{-t}$, the limit assigns zero mass to zero. Denote this strictly positive law by $\nu_z$.

Expanding $\Phi=\exp[t(L-1)]$ proves the compound Poisson representation by uniqueness of Laplace transforms. Its jumps have law $\nu_z$. Taking positive roots shows the very same jump law works on the entire chain $z/\sqrt M$. Other chains may have different jump laws. At zero strength the blank is certain. This is a special case of classical infinite divisibility, with no need for a moment assumption.

## 2. One exact symbol and the ruler argument

On this chain let $J_i$ be independent with law $\nu_z$ and put $r_n(z)=P(\sum_{i=1}^n J_i=d)$, including $r_0=0$. On the same infinite sequence these events are disjoint since partial sums strictly increase. Hence

$$
0\le r_n(z),\qquad \sum_n r_n(z)\le1,\qquad
h(x)=\sum_n r_n(z)\pi_n(x),\quad
\pi_n(x)=e^{-x}x^n/n!,\quad x=t/2^m .
$$

The last sum defines an entire function of $x$. For a common $h$ analytic at zero, the identity theorem at the accumulation point zero fixes all the coefficients of $e^x h(x)$ uniquely. Thus $r_n(z)=r_n$ independently of $z\ne0$. Each original $t$ belongs to its own chain, so the series now holds everywhere even though only local analyticity was used.

At $t=1$ we have $eh(1)\le r_1+(1-r_1)/2$. Equality to one requires $r_1=1$, so every jump has size $d$. In fact for this implication alone it suffices that $\lim_{x\downarrow0}h(x)/x$ exist, since on each chain the limit is $r_1(z)$. Even without regularity the bound at one holds for each phase separately. Only propagation to other waves needs the limit.

## 3. What the Gaussian comparison adds

Average $W(\sqrt t e^{i\theta})$ over phase to get $G_t$. Direct integration gives

$$
\langle G_t,G_s\rangle=e^{-t-s}I_0(2\sqrt{ts})=\sum_n\pi_n(t)\pi_n(s).
$$

The map $G_t\mapsto(\pi_n(t))_{n\ge0}$ extends to an isometry onto real square-summable sequences. A vector orthogonal to every such sequence has a zero exponential generating function and therefore all entries zero. The projection of $R$ onto this radial space has coordinates $a_n$, with $\sum a_n^2\le1$ and $h(t)=\sum a_n\pi_n(t)$. This is entire by locally uniform convergence. Step 2 identifies $a_n=r_n$, including their signs. The sequence entries acquired the interpretation of probabilities through subdivision and positivity.

If $R$ lies in the closed wave span then its projection exhausts it. Indeed $\langle W(z),G_s\rangle=\langle G_t,G_s\rangle$, so the projection has the same pairings with every wave as $R$ by the phase hypothesis. Their difference belongs to the wave span and is orthogonal to it. Consequently

$$
1=\sum r_n^2\le(\sum r_n)^2\le1 .
$$

Only a single entry $r_k=1$ is possible. The sum of $k$ independent jumps is identically $d$, hence $L(u)^k=e^{-ud}$ and each jump equals $d/k$. Conversely, the $k$th coordinate unit vector in the radial representation gives exactly the requisite $R$ for that law. The conclusion is conditional on a **visible** unit reference. No inference from a single binary test to its visibility was made.

## 4. Stability under the exact structural assumptions

If $eh(1)\ge1-\epsilon$ with $0\le\epsilon\le1/2$ and a common weak limit of $h(x)/x$ exists, then $\nu_z(\{d\})\ge1-2\epsilon$. Use the same Poisson count and replace any other increments by $d$. The total variation distance to the fixed-step law is at most the probability of any replacement, $1-e^{-2\epsilon t}$. For instance a 1% relative shortfall permits up to .05824 at $t=3$.

If instead the squared radial projection is at least $1-\epsilon>0$, then $\max r_k\ge1-\epsilon$ by the sum bound. Conditioning on the first $k-1$ jumps gives an atom of $\nu_z$ of mass at least $1-\epsilon$ (a positive supremum of atomic masses is attained). If $(k+1)\epsilon<1$, a union bound gives positive probability to all $k$ jumps being that atom and their sum being $d$. Its location is $d/k$. The variation bound becomes $1-e^{-\epsilon t}$. The size condition matters for identifying the atom from this argument.

For any real coefficients $c$ fixed before measuring, a finite grid of $G_t$ with Gram matrix $K$ and measured probabilities $p$ bounds the squared projection from below by $2c^\top p-c^\top K c$ by positivity of squared distances. Propagate absolute errors using $2\sum_i |c_i|\Delta p_i+\sum_{ij}|c_i c_j|\Delta K_{ij}$. Direct inversion of a noisy Gram matrix is hazardous. None of these estimates relaxes the exact blank, additivity or regularity conditions.

## 5. Broken premises

* **Hidden direction.** Equiprobable increments 1 and 2 have $h(t)=\pi_1(t)/2$ for $d=1$. Add a perpendicular component of length $\sqrt3/2$ to the radial representative. The unit reference is recovered, with all the same wave comparisons. For $d=2$ the squared radial projection is $1/4+1/16$.
* **No common weak response.** Choose increment 1 with probability $.75+.25\cos(2\pi\log_2 t)$ and 2 otherwise for $t>0$. The choice respects every equal split and saturates at one. The response is continuous at zero, but the ratio to strength oscillates. It fails at strength 3.
* **Phase dependence, even with full visibility.** On a ray of angle $\theta$ choose $d/2$ with probability $|\cos 2\theta|$ and $2d$ otherwise. Then $P(Y_z=d)=\pi_2(t)\cos^2 2\theta$. For clarity, realize the real wave vectors as Hermitian arrays $W_{ij}=e^{-t}z^i\bar z^j/\sqrt{i!j!}$ with real Hilbert–Schmidt inner product. They have the prescribed Gram matrix and dense real span by uniqueness of the power series in $z,\bar z$ (convergent on compact sets by Cauchy–Schwarz). Set $R_{22}=1/2$, $R_{04}=R_{40}=\sqrt{24}/8$, all other entries zero. Its squared norm is $1/4+48/64=1$ and its pairing is the stated probability. This example uses only the stated pairings with waves and itself. It need not extend to positive pairings with arbitrary additional quantum states. The fixed-step conclusion fails.
* **Interval in place of an exact point.** Uniform increments on $[.98,1.02]$ hit $[.95,1.05]$ precisely after one jump. That event even has the visible coordinate vector $e_1$. Its probability curve cannot certify a point mass. With increments .01 and 1 several partial sums can fall in the same window, so the disjointness argument itself can fail.
* **No independent subdivision.** For example first draw the Poisson count, then report 0 for zero, $d$ for one and $3d$ for every larger count. The blank and visible response are exact. Independent sums allow $2d$, which the unsplit law forbids.

The proof only selects a distribution. It leaves the action scale, origin of the records, time response, and any physics outside these inputs open.
