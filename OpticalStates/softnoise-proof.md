# A unique optimum with thermal marginals and passive mixing

[Explanation](softnoise.md) · [Literature](softnoise-protocol.md) · [Checks](softnoise-check.md)

## The reduction

Here $N$ counts receivers. Give each one equal-frequency oscillator with a thermal marginal at $\Theta>0$. Use [47E](copyheat-proof.md) units throughout. Prepare the initial joint state by mixing arbitrary thermal modes with a number-preserving linear optical transformation. The preparation is Gaussian, with no squeezing, and is separable by mixing coherent states. A common bath with an unchanged Hamiltonian and a passive mixer alone would leave the initial product unchanged. We pay for creating the differences before mixing.

Let $x=\coth[b\omega/(2k_{\rm B}\Theta)]$, the local variance relative to vacuum, and $A(x)=\operatorname{atanh}(1/x)$. Let $S(x)=g((x-1)/2)$ be thermal entropy in nats. Then $S'=A$, $S''=-1/(x^2-1)$. Set the local displacement differences to $\sqrt{rx}$ with phases absorbed into the passive mixer. This gives local matched error $\Phi(-\sqrt r)$. A larger common amplitude than required raises both the price and the disturbance, so we use equality.

In the direction of the displacement vector (the uniform mode), let the relative quadrature variance be $y$. Rotate to this mode and $N-1$ orthogonal modes. All single modes are thermal, including after this passive rotation. The sum of their relative variances is $Nx$, so the others average $v=(Nx-y)/(N-1)$. Then
$$
 D=-2\log V=N r x y,\qquad
 \frac{W_{\rm signal}}{k_{\rm B}\Theta}=\frac{N r}2 x A(x),\qquad
 \frac{W_{\rm prep}}{k_{\rm B}\Theta}\ge N S(x)-S(y)-(N-1)S(v).
$$
The first equality evaluates the characteristic function in the only displaced mode. The inequality uses the free energy difference at unchanged total energy, subadditivity of entropy in the rotated basis and concavity of $S$. Equality in entropy is attained with independent collective thermal modes of relative variances $y,v,\ldots,v$. Every output has variance $x$ and every pair has covariance $(y-x)/(N-1)$ in vacuum units. This construction realizes exactly the prescribed local thermal states.

The work infimum is attainable as a reversible limit for finite $y,v>1$. In the collective basis change frequencies quasistatically in contact with the bath until the thermal occupations have the target values, holding number operators fixed. Isolate and quench the frequencies back. The initial reversible work plus the quench energy equals the free energy difference at the original Hamiltonian. This requires control of gaps without changing eigenvectors. Include no work recovery after encoding and no common blank preparation cost. The conditional displacements add their mean energy since all first moments vanish. This is a particular physical protocol class.

## Optimal price and strict improvement

For $D\le Nrd$, $d>1$, one needs $1<x\le d$ since $y\ge1$. For $x\le\sqrt d$ independence costs least, and $x A(x)$ decreases, so take $x=\sqrt d$ in this range. For larger $x$ the entropy penalty decreases as $y$ increases up to $x$, so choose $y=d/x$. Thus minimize
$$
 J(x)=\tfrac12 Nr x A(x)+N S(x)-S(d/x)-(N-1)S(v),\qquad
 \sqrt d\le x\le d.
$$
At $\sqrt d$ the correlation derivative is zero. The signal derivative is strictly negative since $A(x)<x/(x^2-1)$ by its power series. At $d$ the correlation derivative tends to positive infinity from $A(y)$, so the optimum is strictly interior and always improves on the independent bound. At fixed $d$ and growing $N$, any fixed interior $x$ pays bounded preparation by Taylor expansion at $x$. Dividing by $N$ and taking $x\uparrow d$ after the large array limit proves optimal cost per receiver tends to $rdA(d)/2$. **This scaling allows fading fringes.** For a fixed visibility floor with fixed $r$, the requirement $D\ge Nrx>Nr$ eventually makes every passive design infeasible.

## Why there is only one best frequency

Let $h=\log x$. The signal is strictly convex in $h$ by its positive series in $e^{-2h}$. For the preparation, differentiate with respect to $h$ to get
$$
 Nx A(x)+y A(y)-(Nx+y)A(v).
$$
Put $t=y/x=d/x^2$, $B=(N-1)/(N-t)$. Expand the derivative in terms
$$
 \frac{x^{-k}}{k+1}\left[N+t^{-k}-(N+t)B^{k+1}\right],\qquad k=0,2,4,\ldots .
$$
On the open interval $0<t<1$, the $k=0$ term increases as $h$ increases. For $k\ge2$ the derivative of the displayed term exceeds
$$
 \frac{k x^{-k}}{k+1}\left[t^{-k}-N+(N+t)B^{k+1}\right]
$$
because $(N+t)B^{k+1}$ decreases. The bracket is positive since
$$
 N(1-B^{k+1})\le 2(k+1)(1-t)<t^{-k}.
$$
Indeed $\max_{[0,1]}2(k+1)(1-t)t^k=2(k/(k+1))^k\le 8/9$ by the binomial expansion. The series converges on each compact interior interval. Thus the preparation derivative increases and $J$ is strictly convex in $h$. Its unique stationary point is the global minimizer. The individual mixer implementing it is not unique.
