# Measuring the lengths of two record branches

[Reader guide](branchreturn.md) · [Assumptions in prior work](branchreturn-protocol.md) · [Optical control](branchreturn-check.md)

## A restricted consequence of ideal filter geometry

Work in a real inner-product space of unnormalized preparation vectors. Normalized states have a linear mass functional $u=1$, and are mixtures of pure states of norm one. On these states a specified pure preparation $x$ has verification probability $K(x,y)=\langle x,y\rangle$ against $y$, between zero and one. This entails reciprocity and positive semidefinite Gram matrices. It is stronger than symmetric numbers in the unit interval. It does not stipulate that the pure states are unit **amplitudes** in complex Hilbert space.

Let $P,Q$ be positive filters for the two records, self-adjoint idempotents with $PQ=QP=0$ and $u(Px)+u(Qx)=u(x)$. Positive means preserving the preparation cone. These are orthogonal projections on the real state space. They need not sum to the identity operator. The remaining projection $R=I-P-Q$ need not preserve positivity. An ideal recording interaction before the filters may be an isometric embedding, preserving $K$. Treat any required apparatus as part of the input. In particular, an arbitrary destructive binary effect is **not** automatically such a filter.

Set $p=u(Px)$ and $q=u(Py)$ for pure $x,y$. The joint probabilities of a specified branch and then passing the verification for the **original** input are
$$
 d_P(x)=K(x,Px)=\|Px\|^2,\qquad d_Q(x)=\|Qx\|^2 .
$$
A factor of the branch probability is already included. For $p>0$, $Px/p$ is a normalized mixture and has norm at most one. Thus $d_P(x)\le p^2$, with equality exactly for a pure conditional state by strict convexity and the unit-norm hypothesis. If the mass is zero take the branch vector to be zero. The same holds for the other branch.

For $D(x)=1-d_P(x)-d_Q(x)$, orthogonality and three Cauchy inequalities yield
$$
 K(x,y)\le
 \sqrt{d_P(x)d_P(y)}+\sqrt{d_Q(x)d_Q(y)}
 +\sqrt{D(x)D(y)} .
$$
This bound is usable with the measured joint return probabilities even in the presence of mixed branches. When all four branch returns take their ideal values it becomes
$$
 K(x,y)\le pq+(1-p)(1-q)+2\sqrt{p(1-p)q(1-q)}
 =\big(\sqrt{pq}+\sqrt{(1-p)(1-q)}\big)^2 .
$$
This is the binary affinity bound of [45V](matchcost-proof.md). Its first geometric input is a preparation overlap that lower-bounds $1-m_\lambda$ for the probe pair at each label. One must still establish this independently and extend both local measurements to a common binary test with the same transition geometry. The verification identities at a few settings do not establish them universally.

In ordinary quantum theory take pure density matrices, real inner product $\operatorname{tr}(XY)$, mass $\operatorname{tr}X$, and $PX=\Pi X\Pi$, $QX=(I-\Pi)X(I-\Pi)$. Pure projected branches are immediate. For an arbitrary effect $E$, the isometry $v\mapsto(\sqrt E v,\sqrt{I-E}v)$ followed by the two block projections realizes the rates, although an actual laboratory instrument with those same rates may alter the branch differently. This is a short standard derivation. Our geometric proof uses the already studied [projector picture](branchreturn-protocol.md) and adds a return-based diagnostic. It need not reconstruct quantum theory.

## Failure with repeatability, reversible phase and a positive Gram matrix

Here is a compact single-system model. In $\mathbb R^5$ use ordinary dots and $u(z)=z_1+z_2+z_3$. Let the normalized set be the convex hull of $e_1,e_2,e_3$ and two full circles of unit vectors
$$
 x_\theta=(a,\sqrt{1-\|a\|^2}\cos\theta,\sqrt{1-\|a\|^2}\sin\theta),
 \qquad y_\theta=(b,\sqrt{1-\|b\|^2}\cos\theta,\sqrt{1-\|b\|^2}\sin\theta)
$$
where $a=(.891,.099,.01)$ and $b=(.5,0,.5)$. These generating points are pure by strict convexity of the Euclidean ball. The minimum same-circle dots are $2\|a\|^2-1$ and $2\|b\|^2-1$, nonnegative. Cross-circle dots range from .13727 to .76373 within rounding. All verification functionals are therefore legitimate. Rotating the last two coordinates is reversible. Take $P$ to keep the first two coordinates only and $Q$ the third only. These maps send each generator to a nonnegative mixture of retained basis vectors, are orthogonal, and repeating a nonzero outcome gives it with certainty. Their sum discards the last two coordinates. It is even the average of identity and a reversible half-turn.

For $x_0,y_0$, $p=.99,q=.5$ and $K=.76372356$ exceeds the ideal limit .59949874. The first filtered branch of $x_0$ is mixed. Its joint return is $.891^2+.099^2=.803682$, below $.99^2=.9801$. The corrected upper bound .76646513 holds. Identity can act as the reversible stage before filtering. This single-system example does not claim purification, a composite-system dilation for every measurement or a realization by optical states. It disproves the inference from the explicitly retained assumptions.

## Two smaller tests of the premises

* Remove self-adjointness. Use a classical bit with pure vertices $e_1,e_2$, coordinate filters and return Gram matrix with diagonal 1 and off-diagonal .9. This is positive definite and the branches remain pure. The bit can be read perfectly by the coordinate measurement, but the stipulated verification accepts the other bit with probability .9. Orthogonality in that return geometry fails. These verification tests are deliberately weak. Perfect selectivity of the verification itself would add another premise.
* Remove positive semidefiniteness. In four coordinates use two basis flags $e_1,e_2$ and the four normalized preparations $(.5,.5,\pm1,0),(.99,.01,0,\pm1)$. Take their convex hull with the two flags. Mass is the sum of the first two coordinates. The symmetric return form is identity on those coordinates, with the remaining block $\left(\begin{smallmatrix}.5&.3\\.3&.0198\end{smallmatrix}\right)$ and zero mixed blocks. All six generators are extreme and all pairwise returns lie in $[0,1]$, including 1 on the diagonal. Both single-coordinate flag filters are self-adjoint for the form and preserve conditional purity. Simultaneous sign reversal is reversible. Yet the positive-sign pair returns .8, exceeding .5995. The remaining block has negative determinant. Symmetry and nonnegative return probabilities alone do not give a Euclidean geometry.

These examples keep a record distinct from its formation. None derives a stochastic selection, energy consumption or irreversible amplification.
