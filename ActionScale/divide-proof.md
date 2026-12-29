# 33R · A midpoint from measured probabilities

[Reader explanation](divide.md) · [Scope and prior art](divide-protocol.md) · [Orientation after fixing the metric](rigid-proof.md)

## 1. Local theorem

Take an open ball $U$ about 0 in a real normed space $E$ of labels, normalized pure rays on $U$ and the transition probabilities $p(x,y)=|\langle\psi_x,\psi_y\rangle|^2$. Put $f(h)=p(0,h)$. Suppose for some $\delta>0$ with $B_\delta\subset U$

* $f(h)\to 1$ as $h\to 0$,
* $p(x,y)=f(y-x)$ for $x,y\in U$ with $\|x-y\|<\delta$,
* $f(h)=f(h/\sqrt2)^2$ for $\|h\|<\delta$.

Then $p(x,y)=\exp[-Q(y-x)]$ throughout $U$ for a continuous positive semidefinite quadratic form on $E$. No phase or splitting transformation is specified. Only the positive definiteness of the probability kernel, its range and diagonal enter this part. Global versions follow also from classical probability characterization along lines. See [Pólya and Schoenberg](divide-protocol.md).

### Squared distances

Iteration and continuity at zero exclude zeros of $f$ in $B_\delta$. Take $x_i$ in $V=B_{\delta/2}$. Write $D(x,y)=-\log p(x,y)$ on $V$. The Hilbert–Schmidt inner product of the two unit projectors at $2^{-n/2}x_i$ and $2^{-n/2}x_j$ is
$$
p(x_i,x_j)^{2^{-n}} .
$$
Thus the squared distances between the projectors multiplied by $2^{(n-1)/2}$ tend to $D(x_i,x_j)$, by $2^n(1-e^{-D/2^n})\to D$. Center each configuration at the image of zero. Its limiting Gram matrix has entries
$$
\tfrac12[D(0,x_i)+D(0,x_j)-D(x_i,x_j)].
$$
This matrix is positive semidefinite on every finite list. Taking the real span of formal symbols with that inner product and factoring out null vectors gives one Hilbert embedding $L$ after completion. It sends zero to zero. Continuity follows from the local difference law at the diagonal.

### Equal division twice fixes every midpoint

For $a,b\in V$, $m=(a+b)/2$, both $D(a,m)$ and $D(m,b)$ equal $D(a,b)/4$ by applying division twice to the difference. Therefore
$$
\|L(m)-(L(a)+L(b))/2\|^2
=\tfrac12[D(a,m)+D(m,b)]-\tfrac14D(a,b)=0.
$$
Iterate and use continuity to preserve every convex combination on a segment. The extension $L(x)=nL(x/n)$ for any large integer $n$ is well defined by the segment from 0, additive by the midpoint identity after scaling and continuous at 0. Hence it is real linear. This gives $Q(h)=\|Lh\|^2$ on $E$, with $-\log f(h)=Q(h)$ for $\|h\|<\delta$ by taking the pair $\pm h/2$.

### Farther pairs

On a straight line $a+tb$ through $U$, the projector Gram kernel on each short interval is $e^{-Q(b)(t-s)^2}$. It is also the Gram kernel of
$$
e^{-Q(b)t^2}\big((\sqrt{2Q(b)}\,t)^n/\sqrt{n!}\big)_{n\ge0}.
$$
The latter is real analytic in norm by local uniform convergence of its complexified series. The equality of Gram matrices induces a linear isometry on the closed span, so the actual projector curve is real analytic on each interval. This includes $Q(b)=0$. Its product with a fixed projector at one point is real analytic on the connected parameter interval. Equality with the Gaussian close to that point extends through the whole interval. This argument uses offset invariance for nearby pairs **throughout** the domain. If checked only around zero, the conclusion is confined there.

Conversely every such quadratic form works, for example with real $Lx$ as coherent labels in a complexified Hilbert space. Zero-cost shifts then leave rays identical. For a general realization apply [33Q §1](rigid-proof.md#1-why-arbitrary-nonlinear-phases-are-impossible) in the seminorm quotient. Its line argument uses only small real multiples of any two directions. The tangent isometry extends by completion, even if $L(U)$ contains no ball in that completion.

## 2. What remains arbitrary

If a unitary clock advances labels linearly, $Q$ is invariant, first on short vectors and then by scaling. On a rotating plane this gives $Q(z)=\nu|z|^2$ with $\nu\ge0$. On a single real $L^2$ time line a continuous quadratic form corresponds to a bounded positive operator. Translation invariance makes it a Fourier multiplier, by the spectral theorem for translations, with an essentially bounded even nonnegative weight. All such weights work. For example both 1 and $1+1/(1+\omega^2)$ in chosen time units satisfy the hypotheses. The quotient is represented by multiplying by the square root of the weight and taking the closure of its range, with no nonzero stationary vector. The shift and lower spectral bound of [33Q](rigid-proof.md) then fix the phase orientation on that space. Multiple channels can have a positive matrix weight with the reality condition. This argument selects neither the [harmonic extension cost](../ActionScale/README.md) for a particular physical signal nor its absolute unit.

## 3. Remove one premise

* **Offsets.** The two coherent amplitudes $(\sqrt{.75}z,.5|z|e^{ik\arg z})$, extended at zero, have $f=e^{-|z|^2}$ and advance with $H=N_1+kN_2$ for positive integer $k$. The third harmonic changes the squared distance for the offset pair from 1 to 2. The ninth passes this one comparison. [Cases](divide-data.csv).
* **Division.** Use $D(z)|1\rangle$ with $D(z)=\exp(za^\dagger-\bar z a)$. The Weyl phase drops out and normal ordering gives $\langle1|D(u)|1\rangle=e^{-|u|^2/2}(1-|u|^2)$. Thus $p=e^{-d^2}(1-d^2)^2$ for $d=|z-w|$, translation invariant with a lower-bounded clock $N-1$. The reference ray is excited. At $d=.5$ the original probability .43808 differs from the divided .45652. [Direct matrix exponentials](divide-displace.csv). Adding instead an amplitude proportional to $z^2$ with clock weight two can have a unique ground but breaks both laws.
* **Continuity.** A separate orthogonal vector for every real label obeys both identities, with discontinuous probabilities on the diagonal. This uses a nonseparable space and need not admit a strongly continuous moving clock.
* **Positivity.** A tempting translation-invariant formula $e^{-d^4}$ already fails as a probability Gram matrix on 21 real points. It also fails division. [Controls](divide-controls.csv).

## 4. Accuracy and failure of a stability inference

Consider real coherent coordinates $(x,(\cos Kx-1)/K,\sin(Kx)/K)$. At separation $d$,
$$
-\log p_K=d^2+2(1-\cos Kd)/K^2.
$$
Offsets hold exactly. The correction ranges from 0 to $4/K^2$ and its divided counterpart from 0 to $8/K^2$, hence the uniform absolute probability error in division is at most $8/K^2$. But the small-distance coefficient is 2 for every $K$, while $-\log p_K(1)$ tends to 1. Even uniform accuracy in the division law alone cannot calibrate this local coefficient. No moving clock is claimed for this example. [Resolution scan](divide-near.csv).

The [rank-two numerical test](divide-midpoint.csv) uses 24 points in three dimensions with one exact midpoint. The limiting distance formula loses accuracy in floating point. Maximum error falls to $7.1\,10^{-9}$ at $n=24$ and grows to $8.0\,10^{-5}$ at $n=40$ from subtracting nearby numbers. The direct logarithm passes $10^{-10}$. These are deterministic errors, separate from any experimental statistics.
