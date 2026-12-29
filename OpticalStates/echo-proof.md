# 36U · A single echo fixes the measured transformation up to one scalar

[Reader's picture](echo.md) · [Protocol](echo-protocol.md) · [Finite tests](echo-check.md)

## Premises

Use the calibrated plane, normalized quiet scans and amplitudes of [36T](reverse-proof.md#operational-setup). Ordinary displacements translate scans and passive rotations rotate them. $G(z)=e^{-|z|^2}$ is the blank scan in measure $d^2z/\pi$. Let a centered device $F$ carry every displacement of every available input through by $S=\mathrm{diag}(g,1/g)$, $g>1$. This is equality of the full scans. Mixtures are averaged with no access to the choice, and inputs with equal scans have equal output scans. Classical randomizations by $G$ and available scans are allowed. These hypotheses apply on repeated use, with any intermediate rotation. The only required return is
$$
F J F(0) \text{ has blank scan},\qquad J=O_{\pi/2},\qquad
O_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}.
$$
Here $0$ denotes blank input. If only the zero-displacement probability one is stipulated, the [one-mode theorem](silent-proof.md#a-weak-tap-gives-the-local-inequality) suffices to infer the whole blank scan, since a positive trace-one table with vacuum diagonal one is vacuum. With the entire blank scan given, the derivation below uses scalar probabilities and the weak tap inequality. No arbitrary quantum channel extension, separate inverse, reciprocal test, output Gaussianity, or factorization into a physical state and detector loss is presumed.

## Claim

For the measured scan of $X$ write $\phi_X(k)=\int e^{ik^T z}Q_X(z)\,d^2z/\pi$. There exists one $0\le a\le1$ such that for every finite word of drives and rotations with real wave matrix $L$,
$$
\boxed{\displaystyle
\phi_{\rm out}(k)=\phi_X(L^Tk)
\exp\left[-\frac{2-a}{8}(|k|^2-|L^Tk|^2)\right].} \tag{1}
$$
The scalar is unique at any nontrivial gain. This fixes all available **one-mode quiet observations**. The exponential by itself can grow and need not represent an independent noise distribution. Equation (1) does not claim that every mathematical input is available, or that inverse attenuation is a positive operation on all states.

## 1. Determine the transformation from a blank

Write $f=Q_{F(0)}$. Exchange the two displacement distributions $Q_X$ and $G$ between blank and $X$ as in [36T](reverse-proof.md#exchange-the-distributions). Both input scans are $Q_X*G$. Equality through $F$ gives
$$
Q_{F(X)}*(S_*G)= f*(S_*Q_X).
$$
Thus $\phi_{F(X)}(k)=\widehat f(k)\phi_X(S^Tk)/\widehat G(S^Tk)$ and $\widehat G(k)=e^{-|k|^2/4}$ never vanishes. No inverse transform of a growing function is needed.

Insert $X=J F(0)$. Then $f*((SJ)_*f)=G*(S_*G)$. By [normal decomposition](reverse-protocol.md) both independent terms on the left have Gaussian distributions. The mean vanishes even without assuming centering because $(I+SJ)m=0$ implies $m=0$ by $(SJ)^2=-I$. The echo fixes
$$
A+SJ A J^T S^T=2(I+R),\qquad A=4\operatorname{Cov}(f),\quad R=SS^T .
$$
Let $V=A-I$. This is a definition in scan coordinates, consistent with the physical covariance when its one-mode representation is used. For any centered Gaussian input with analogous matrix $U$, exponent comparison gives
$$
U\longmapsto S U S^T+V-R .
$$
This formula has the algebraic form of the [standard Gaussian update, Eq. 108](https://arxiv.org/pdf/1110.3234#page=20), but its last term can be indefinite. It follows here on the available inputs by the exchange argument.

## 2. A stationary maximum excludes the cross term

With $h=g^2$, the diagonal relation is $V_{11}+hV_{22}=1+h$. The off-diagonal terms cancel. Write
$$
V=I+a(R-I)+\begin{pmatrix}0&c\\c&0\end{pmatrix}
$$
for real $a,c$. At a general intervening angle the output has scan matrix
$$
A_\theta=I+V+S O_\theta(V-I) O_\theta^T S^T .
$$
The centered quiet probability is $P(\theta)=2/\sqrt{\det A_\theta}$. At $\theta=\pi/2$, $A_\theta=2I$ and $P=1$. The derivative of the trace there is $2c(h-h^{-1})$, so by logarithmic differentiation
$$
P'(\pi/2)=-c(h-h^{-1})/2 .
$$
A differentiable probability attaining one at an interior point has zero derivative. Thus $c=0$. Only nearby angles on both sides are used. Without the possibility of changing the angle, the same cancellation at exactly $J$ cannot remove this term.

## 3. One weak tap fixes the allowed interval

For a centered Gaussian scan $f(z)=2(\det A)^{-1/2}e^{-2z^T A^{-1}z}$, the first weak tap term of [36M](silent-proof.md#a-weak-tap-gives-the-local-inequality) gives
$$
0\le (1+\Delta_z/4) f(0)
=f(0)(1-\mathrm{tr}\,A^{-1})
=f(0)\frac{\det V-1}{\det A}.
$$
The last equality is the two-dimensional determinant identity for $A=I+V$. Now $\det V-1=a(1-a)(g-1/g)^2$. Hence $0\le a\le1$. Bounding only the peak height of $f$ would allow $a>1$. For instance $a=1.1$, $g=2$ gives a plausible peak about .80144 but a negative initial tap slope.

## 4. Every word and every available input

Substitute $V=I+a(R-I)$ in step 1. This gives (1) for a single $S$. Pure rotations satisfy it since they preserve Euclidean length. On multiplying any two steps the difference of squared lengths telescopes. Induct to prove the claim. In particular a word with identity wave matrix has identity action on all observed scans. Displacements can be added with their known translations. No assumed absence of a phase in an interferometer controlling a superposition of two different words follows from this result.

For vacuum the scan matrix of any word is $(2-a)I+aLL^T$. Since $\det L=1$,
$$
P_L(0)=\left[1+\tfrac14 a(2-a)(\mathrm{tr}(LL^T)-2)\right]^{-1/2}.
$$
For $L=S$ the trace excess is $(g-1/g)^2$ and the rate determines $a$ uniquely on $[0,1]$. For $L=S O_\theta S$ it is $(h-1/h)^2\cos^2\theta$. The inferred value of $a$ is ill-conditioned near 1. Fitting $a(2-a)$ avoids the square-root inversion for predicting other centered rates. At $g=1$ the argument for removing $c$ degenerates, but $V$ has trace two from the echo. The weak tap inequality implies $\det V\ge1$, forcing $V=I$. All $a$ are observationally equivalent for pure rotations.

## 5. What the scalar does and does not explain

Every $a$ is attainable on a family described in [36T](reverse-proof.md#a-continuum-of-counterexamples-to-inversion-alone). At $a=0$ use ordinary wave labels. At $a>0$ apply the ideal transformations before a common final optical attenuation of power transmission $a$, with the calibrated displacement adjusted accordingly. This proves existence. It does not establish that each possible input scan in any model satisfying the premises comes from a physical state before that loss. In particular writing a characteristic function with a positive quadratic exponential factor can undo a smoothing formally while producing an inadmissible result. Whether stronger composition assumptions enforce such a representation is the next question.

Conventional quantum mechanics on an unrestricted input space uses the Gaussian channel noise condition [Eqs. 109–110](https://arxiv.org/pdf/1110.3234#page=20). With symplectic $S$, added noise must be positive semidefinite. Here $(1-a)(I-R)$ is indefinite for $a<1$, so a channel on **all** states of the measured mode with this update would require $a=1$. This is why the restrictions on available preparations cannot be dropped silently.
