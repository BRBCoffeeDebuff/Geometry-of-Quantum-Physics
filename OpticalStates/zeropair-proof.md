# Sharp contrast bounds away from the trine equality face

[Reader](zeropair.md) · [Comparison](zeropair-protocol.md) · [Verification](zeropair-check.md)

Keep the [50J sign rules and scores](freecurves-proof.md). All variables are dimensionless. At $C=0$ the sharp bounds differ. The target is an average pair **product** on a centered preparation. This need not mean the two readers are independent at any given pure input.

## Quantum ceiling

Write $F,G$ for the [49C Choi score operators](phaseprice-proof.md), so $R-\lambda C$ is the expectation of $F-\lambda G$ in a normalized Choi state. For $\lambda\ge0$ its top eigenvalue is the largest of
$$\frac{\sqrt{3+\lambda^2}-\lambda}{3},\qquad
\frac{2(1-\lambda)}{3},\qquad
\frac{1+\lambda}{3}.$$
Indeed the symmetric outer block has entries $0,1/\sqrt3,1/\sqrt3,-2\lambda/3$. The middle symmetric coupling is $2/3$ with diagonal $-2\lambda/3$. In the zero-sum plane the coupling is $-1/3$ and the diagonal $\lambda/3$. Unpaired extreme strings give zero. Equating the first and last, with the middle smaller, gives
$$\lambda=(\sqrt{10}-2)/3,\qquad R-\lambda C\le Q=(1+\sqrt{10})/9.$$

To attain $C=0$, take the outer eigenvector proportional to $|0\rangle D_0+\sqrt3 Q |1\rangle D_1$, averaging its projector with its simultaneous bit flip on all four qubits. This has reference marginal $I/2$ and positive $C$. Let $h=(|001\rangle-|010\rangle)/\sqrt2$. The projector of $(|0\rangle h-|1\rangle X^{\otimes3}h)/\sqrt2$ has the same marginal, eigenvalue $Q$ and $C=-1/3$. Mix the two to reach zero. A positive normalized Choi state with that marginal defines a channel. Thus $R_{\rm quantum}=Q=0.46247529557\ldots$ exactly.

## Planar geometry

As in 50J average over all common rotations, reflections and reader permutations. The scores are unchanged. The resulting single means are $R\,u\cdot a$, the pair products vanish and the triple must be proportional to
$$u\cdot H,\qquad H=a(b\cdot c)+b(c\cdot a)+c(a\cdot b).$$
Indeed a symmetric trilinear vector on the diagonal $a=b=c$ is a multiple of $a|a|^2$ by reflection and rotation covariance. Polarization fixes the rest. For $R>0$ write the triple as $-R d\,u\cdot H$, with $d$ unrestricted. For signed unit complex axes define $B$ as their sum, $P$ their product and $t=|B|^2$. Then the eight probabilities are obtained from
$$8p=1+R u\cdot W,\qquad W=(1+2d)B-dP\bar B^2.$$
For each sign the most adverse input is opposite $W$. Thus $R\max |W|\le1$ is necessary and sufficient.

The cubic discriminant for the three unit roots gives
$$8\Re(P\bar B^3)-t^2-18t+27=\prod_{i<j}|z_i-z_j|^2\ge0.$$
This is also the [three-phase trace domain](zeropair-protocol.md). It follows directly by expanding the discriminant of $x^3-Bx^2+P\bar Bx-P$ and dividing by $-P^2$. For $d(1+2d)\ge0$,
$$|W|^2\le f(t,d)=(1+2d)^2t+d^2t^2-\tfrac14 d(1+2d)(t^2+18t-27).$$
For two equal axes and a third displaced by $\theta$, equality holds for **any** $d$, and $t=5+4\cos\theta$ spans $[1,9]$.

### A short counterexample

Take $d=1/3$. Then $f=40/9-(t-5)^2/36$. Hence $R=3/\sqrt{40}=0.4743416\ldots$ is feasible for every input and all dials. Equality occurs with two equal axes and the third at a right angle. This already exceeds $Q$. No numerical optimization enters the separation.

### The exact optimum

Let $t_*$ be a root in $(4.56648,4.56649)$ of
$$(1+2d)(2-5d)-td(1-2d)=0,\qquad
d=d(t)=\frac{t^2+2t-27}{4(t^2-10t+27)}.$$
The left side is positive at the lower rational endpoint and negative at the upper. The denominator stays positive. On the bracket $0.34<d<0.35$ by direct bounds. Put $d_*=d(t_*)$. Both partial derivatives of $f$ vanish there.

For fixed $t_*$ the repeated-axis realization has squared norm $f(t_*,d)$ for every real $d$. It is a convex quadratic in $d$, minimized at $d_*$. Thus every competitor pays at least $f(t_*,d_*)$ in maximum squared norm. Conversely at $d_*$ the upper bound applies globally, with quadratic coefficient $d_*(2d_*-1)/4<0$ in $t$, so its maximum occurs at $t_*$. This is attained by the repeated axes. Therefore
$$R_{\rm planar}=f(t_*,d_*)^{-1/2}=0.47462405799\ldots.$$
This establishes the optimum over the original unsymmetrized class as well, because averaging preserves both scores. It does not establish uniqueness of the maximizing device.

## Observable comparison

The supporting inequality $R-\lambda C\le Q$ avoids tuning the measured pair score exactly to zero. A trusted controller chooses a single-sign task with probability $1/(1+\lambda)$ and a pair task otherwise. Choose a random reader or pair, and an axis uniformly from two perpendicular directions. In a single task send a uniformly random eigenstate of that axis and count a success when the sign matches. In a pair task send $I/2$ and count opposite signs. Keep all three readouts on each trial with no leakage of the task to the channel. These finite averages give the half-traces defining the scores. The quantum success ceiling is exactly $2/3$, while the planar maximizer gives $0.67104483\ldots$. This assumes the trusted states and Pauli tests, not arbitrary uncalibrated response boxes. A high score would first demand audits of source labels, calibrations, timing and discarded records.
