# The exact population forced by a finite phase circle

[Picture](eightphases.md) · [Prior work](eightphases-protocol.md) · [Independent checks](eightphases-check.md)

## One dial with a continuous distribution

Use the calibrated wave mode of interest and an orthogonal complement. Passive optics can put any known one-particle wave shape in the first mode. All coherent probes are blank outside it, and silence is tested **jointly**. Write $|n\rangle$ for $n$ excitations in this mode and vacuum in the rest, $P=|1\rangle\langle1|$, and $F=\mathrm{Tr}(\rho P)$ for any trace-one positive state. Let $q_n(t)=e^{-t}t^n/n!$.

With a uniform common phase the coherent projector averages to $\sum q_n |n\rangle\langle n|$ by the [known phase average](eightphases-protocol.md). All spectator excitations have eigenvalue zero. For $1<t<2$, $q_1$ strictly exceeds every other weight. The greatest competing weight is $b_\infty=\max(q_0,q_2)$. Thus the quiet probability $p$ obeys
$$
 p\le b_\infty+(q_1-b_\infty)F .
$$
The gap is $e^{-t}(t-1)$ up to $\sqrt2$ and $e^{-t}(t-t^2/2)$ thereafter, increasing and then decreasing on this interval by differentiation. Outside the interval the gap is nonpositive. Hence $t=\sqrt2$ is best for this **absolute probability gap** with a continuous phase. The optimum for other loss functions or finite phase sets is not asserted. At equality $p=q_1$ the only state is $P$. This uses random settings on a continuum, though only the average probability is needed.

## A finite circle

Fix $t=\sqrt2$ and $M\ge2$ equally spaced phases. Write $a=q_1$ and omit $t$ below. By the discrete Fourier sum the averaged operator is
$$
 A=\sum_{j=0}^{M-1}|v_j\rangle\langle v_j|,\qquad
 v_j=\sum_{n\equiv j\bmod M}\sqrt{q_n}|n\rangle .
$$
These are the unnormalized [circular superpositions](eightphases-protocol.md). Put $b=\|v_0\|^2$ and $c=\|v_1\|^2-a>0$. Class zero is largest among classes other than one because $q_0=q_2$ and the weights decrease from index two onward. For $M=2,3$, $b>a$ (the first two terms already suffice). The normalized class-zero projector has no target population and mean $b$. Mix it with a zero eigenvector in the same class orthogonal to $v_0$ to achieve $a$. All individual readings then equal $a$ by rotation symmetry.

For $M\ge4$ one has $b<a$ and $2b-c>a$. For instance $b\ge q_0>.243$, $b\le q_0+\sum_{n\ge4}q_n<.300$ and $c\le\sum_{n\ge5}q_n<.015$, whereas $.343<a<.344$. Consider
$$
 D=a-b+\frac{ac}{b-c},\qquad A\le bI+D P .
$$
Outside class one this bound is immediate. In that class use $|1\rangle$ and $e=(v_1-\sqrt a|1\rangle)/\sqrt c$. The difference of the right and left operators on their span is
$$
 \begin{pmatrix} ac/(b-c)&-\sqrt{ac}\\ -\sqrt{ac}&b-c\end{pmatrix},
$$
positive with determinant zero. All remaining directions in that class see $bI$. Therefore
$$
 F\ge\max(0,(p-b)/D),\qquad F_{\min}(p=a)=\frac{(a-b)(b-c)}{b(a-b+c)} .
$$
To see that the second expression is attained, put $F=(a-b)/D$ and form
$$
 x=\sqrt F\left(|1\rangle+\frac{\sqrt{ac}}{b-c}e\right),\qquad
 \rho=|x\rangle\langle x|+(1-\|x\|^2)|v_0\rangle\langle v_0|/b .
$$
Indeed $1-F=ac/[b(a-b+c)]$ and $(\|x\|^2-F)/(1-F)=(a-b)/(b-c)<1$. Both components saturate the operator inequality. Their projectors are invariant under the discrete rotations, so **each** reading equals the target probability. Keeping all phase labels cannot improve this bound when the readings agree exactly. If the input were assumed number diagonal even one setting would give the continuous-phase formula.

## Arbitrary finite lists still leave an ambiguity

Let $S$ span any finite set of multimode coherent probe vectors. The chosen $|1\rangle$ cannot lie in $S$. Otherwise restricting the holomorphic representation to the line of its occupied mode would express $z$ as a finite sum of exponentials $e^{\lambda z}$. Group equal slopes. Two derivatives and the linear independence of distinct exponentials (Vandermonde matrix at zero) force all nonzero slopes to have zero coefficients. A constant cannot give $z$.

If $|1\rangle$ has a nonzero projection onto $S$, multiply its nonzero orthogonal component by a phase. The new ray is different, has the same norm, and has identical overlaps with every listed probe. If the projection vanishes, choose another unit vector in the infinite-dimensional complement. Thus exact uniqueness by finitely many joint coherent silence tests fails without further restrictions. This does not contradict [46F](oneshell-proof.md), which imposes an excitation cutoff for finite interpolation. An adaptively chosen **fixed finite list** is subject to the same obstruction.
