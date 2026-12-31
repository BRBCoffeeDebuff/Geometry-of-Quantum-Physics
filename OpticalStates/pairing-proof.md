# 37B · Phase pairing from the slope of a return probability

[Reader's picture](pairing.md) · [Prior results and frozen comparison](pairing-protocol.md) · [Instrument and numerical audit](pairing-check.md)

## Hypotheses and conclusion

Take $m$ finite complex wave coordinates, each written as two neighboring real components. $J$ denotes multiplication by $i$ on each pair. Define $\omega(x,y)=x^T J y$. Fix the scale in [36M, premises 1 and 2](silent-proof.md#premises-and-claim). In particular the displaced all-quiet probability $Q_X(z)$ is a continuous density in $d^{2m}z/\pi^m$, blank has $G(z)=e^{-|z|^2}$ and discarding arms integrates over them. Each single-mode quiet probability is at most one. Passive networks $U\in U(m)$ rotate the scan and the displacement. We assume the following controls and substitutions.

1. A device $F$ and its two-sided reverse on available scans carry applied displacements through by real invertible matrices $M$ and $M^{-1}$. This is equality of the whole resulting scan at every reference setting. Independent displacement mixtures average, and identical input scans substitute in the device. Include lotteries with the blank and available scan densities as in [37A](oriented-proof.md#1-what-an-inverse-buys). Remove a fixed output displacement and adjust the reverse accordingly.
2. The centered output for blank differs from blank. The devices can be reused in the finite circuits below. On adjoining a single independent spare mode their action on product inputs preserves the independent spare. Require the same shift and substitution laws on joints with displacement matrices $M\oplus I$ and $M^{-1}\oplus I$. Include passive coupling of the spare with any mode before and after use.
3. For the bound on an effective transmission only, include the local weak-tap tests of [36M](silent-proof.md#a-weak-tap-gives-the-local-inequality). The phase-pairing conclusion needs only the upper bound on probabilities and the preceding assumptions.

Then

$$
\boxed{M^T J M=J},\qquad
4\operatorname{Cov}(Q_{F(0)})-2I=a(MM^T-I)
$$

for a single $a>0$, with $a\le1$ including item 3. This covers coincident gains and inactive directions. In particular absolute volume alone would be insufficient. The proof needs no access to all Gaussian inputs, no extension to unrestricted channels, no limiting circuit of increasing length and no continuity hypothesis on untested devices. It uses continuously variable reference settings and exact equalities.

## A distribution identity

Write $\chi_X(k)=\widehat Q_X(k)/\widehat G(k)$ with the ordinary characteristic function and $\widehat G=e^{-|k|^2/4}$. In any finite dimension the [displacement exchange in 37A](oriented-proof.md#1-what-an-inverse-buys) gives $\chi_{F(X)}(k)=\chi_{F(0)}(k)\chi_X(M^Tk)$. On the reverse of blank it yields

$$
Q_{F(0)}*(M_* Q_{F^{-1}(0)})=G*(M_*G).
$$

Cramér's theorem applied to every real projection makes the two blank outputs Gaussian. Centering the first centers the reverse. A word $W$ therefore has a real shift matrix $L$ and real symmetric matrix $B_W=4\operatorname{Cov}(Q_{W(0)})-2I$, with

$$
\chi_{W(X)}(k)=e^{-k^TB_W k/8}\chi_X(L^T k),\qquad
B_{UV}=B_U+L_U B_V L_U^T . \tag{1}
$$

The reverse has $B_{W^{-1}}=-L^{-1}B_W L^{-T}$. On the enlarged space replace $B_W$ by $B_W\oplus0$ from product action on blank. The multiplier in (1) can grow. We use it only in identities on actual inputs. No covariance sign for $B_W$ is imposed.

## 1. A blank spectator measures a matrix

For any word let $N_W=L^{-T}$ and $K_W=B_W N_W$. Start with joint blank, apply $W^{-1}$, mix an input direction $v$ with the spare by angle $t$, and apply $W$. The complex unit vector $v$ also denotes the real two-column isometry $z\mapsto vz$ from the spare into the system when used as a real matrix. The passive mixer is

$$
R_t=\begin{pmatrix}I+(\cos t-1)vv^T&v\sin t\\-v^T\sin t& I\cos t\end{pmatrix}
$$

in real form. At zero the echo returns blank. By (1) the derivative of its output scan matrix $4\operatorname{Cov}(Q)$ at zero is

$$
\begin{pmatrix}0&K_W v\\ v^T K_W^T&0\end{pmatrix}.
$$

Indeed the reverse supplies $-L^{-1}B_W L^{-T}$ in the system block, differentiation of $R_t$ puts its negative into the cross block, and the last device multiplies that block by $L$.

Read the normalized sum of the spare and any output direction $u$. In its two real coordinates the scan matrix $A(t)$ starts at $2I$ and has derivative the symmetric part of $u^T K_W v$. Its centered quiet probability is $p(t)=2/\sqrt{\det A(t)}$. It attains one at the interior point zero. Thus

$$
0=p'(0)=-\tfrac14\operatorname{tr}(u^T K_W v)
=-\tfrac12\operatorname{Re}(u^\dagger K_W^{+}v), \tag{2}
$$

where the middle expression uses real isometries and $K_W^+$ is the complex-linear part of the real-linear map. A complex-antilinear scalar map has real trace zero. Choose the coordinate directions for $u,v$ and turn $u$ also by $i$. Both real and imaginary entries vanish. **Every tested $K_W$ must be purely antilinear.** This differentiation concerns an explicit Gaussian matrix product. No derivative of the device as an unknown function of an angle was taken.

## 2. Two passes fix the conjugating part

Write real-linear maps in complex coordinates as

$$
M z=Pz+Q\bar z,\qquad N z=Rz+S\bar z,\qquad K z=H\bar z,
$$

where $N=M^{-T}$ and $K=B_F N$. Here $Q$ without a subscript is a matrix. Since the centered blank changed, $B_F\ne0$ and $H\ne0$. Also $Q\ne0$. Otherwise $B_F=K M^T$ would be purely antilinear and so have zero real trace. The positive definite matrix $2I+B_F$ would then have average eigenvalue two. The all-quiet peak $2^m/\sqrt{\det(2I+B_F)}\le1$ forces equality in the arithmetic-geometric mean inequality, giving $B_F=0$.

From (1) one has $K_{AB}=K_A N_B+L_A K_B$. For a passive $U$ we have $K_U=0$ and $N_U=U$. For $W=FUF$ the complex-linear part of $K_W$ must vanish by (2), so

$$
H\bar U\bar S+Q\bar U\bar H=0 \quad\text{for all passive }U . \tag{3}
$$

The complex span of the unitaries is the whole matrix space. For example the $m^2$ products of cyclic shifts with powers of the diagonal matrix of consecutive $m$th roots of unity form an orthogonal basis in the matrix inner product. Replacing $\bar U$ by each matrix unit shows $H_{ij}\bar S_{kl}=-Q_{ij}\bar H_{kl}$ for every choice of indices. Choose a nonzero entry of $H$ and use $Q\ne0$. The two nonzero simple tensors are proportional in each factor. Hence

$$
H=cQ,\qquad S=-(\bar c/c) Q .
$$

The real transpose of $M$ acts as $P^\dagger z+Q^T\bar z$. Thus the complex-linear part of $B_F=K M^T$ is $cQQ^\dagger$. It is Hermitian by real symmetry of $B_F$. Hence $c$ is real. In fact $c>0$ since the all-quiet peak inequality forces $\operatorname{tr}_{\mathbb R} B_F>0$ for changed blank, and this trace is $2c\operatorname{tr}(QQ^\dagger)$. We have obtained $S=-Q$.

## 3. Three passes fix the remaining part

Write $K_W z=H_W\bar z$ for $W=FUF$ and let $Q_W$ be the conjugating block of $L_W$. Apply (2) to $WVF$ for every passive $V$. The same calculation as (3) gives

$$
(H_W-c Q_W)\bar V\bar Q=0 .
$$

Since $Q\ne0$ and the $\bar V$ span all matrices, $H_W=cQ_W$. But multiplication gives

$$
H_W=H\bar U\bar R+PUH,\qquad Q_W=Q\bar U\bar P+PUQ .
$$

Subtracting implies $Q\bar U(\bar R-\bar P)=0$ for all $U$. Thus $R=P$, completing the argument, even when $Q$ is singular. In real coordinates

$$
M^{-T}=J^{-1}MJ,\qquad K=\frac c2(M-M^{-T}).
$$

Multiplying the first identity on the left by $M^T$ and using $J^{-1}=-J$ gives $M^T J M=J$. Multiplying the second by $M^T$ gives $B_F=a(MM^T-I)$ with $a=c/2>0$. The proof used at most three forward applications of $F$ and their physical inverses in each return experiment. A finite passive basis suffices in (3) and its three-pass version. The slope tests still use behavior arbitrarily close to zero. There is no assertion that finitely many noisy launches establish an exact identity.

## 4. Scale and counterexamples

Now the ordinary [Bloch–Messiah reduction](multi-protocol.md) applies. In a stretched output plane, gain $g>1$ gives $A=2I+a[\operatorname{diag}(g^2,g^{-2})-I]$. Some gain is nontrivial since blank changed. The [one-mode weak-tap inequality](echo-proof.md#3-one-weak-tap-fixes-the-allowed-interval) requires $\det(A-I)\ge1$. Expanding gives $a(1-a)(g-1/g)^2\ge0$, hence $a\le1$. This step is separate from the proof of symplecticity. Formula (1) now telescopes with this single coefficient on all available words. The further state and instrument results require the additional resource and locality hypotheses in [36V](latent-proof.md) through [36X](mixing-proof.md).

* If blank is unchanged, set $B_F=0$. Any invertible real map on classical random wave labels with the calibrated Gaussian blank readout satisfies the laws. Thus the nonzero response matters.
* Without access to a spare reference on which the operation is genuinely local, transpose the entire quantum state and follow it by a symplectic squeeze. This is invertible and positive on the system in isolation. It changes the blank and reverses $J$. The local extension would fail. If mixing between two groups is entirely unavailable, a genuine stretch on one group and a reversible classical magnifier on the other also evade the proof. A spare entangled with hidden device memory is outside the product assumption.
* The finite word length refers to tests of the response identity, not to tomography of arbitrary inputs. The inverse, interchangeable mixtures, reference action and calibrated rotations are substantive premises. A reversible transformation on known amplitude labels alone does not give these rules for other preparations.

[Worked violations, earlier failed control and error budget](pairing-check.md)
