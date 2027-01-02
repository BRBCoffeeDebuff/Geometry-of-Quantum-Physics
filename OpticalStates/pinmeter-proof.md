# Isolated amount constraints have zero harmonic capacity

[Reader](pinmeter.md) · [Checks](pinmeter-check.md) · [Literature and protocol](pinmeter-protocol.md)

## Geometry being tested

On a circle let the first half $\theta=\pi t$, $0\le t\le1$, encode the fraction of action given to a meter. Complete the other half freely and smoothly. For its unit response column $F(\theta)$ let the report probability be the squared norm of its second component. Use

$$
E(F)=\sum_{k\ne0}|k|\,\|F_k\|^2
=\int\!\!\int \frac{\|F(\theta)-F(\phi)\|^2}{4\sin^2((\theta-\phi)/2)}
\,d\mu(\theta)d\mu(\phi),\qquad d\mu=d\theta/(2\pi).
$$

The identity follows on a Fourier mode by summing a geometric series and then by orthogonality. This is the normalized minimum Dirichlet energy of a disk filling. The boundary data now have unit norm. In [33G](../ActionScale/boundary-proof.md) the boundary was the primitive of a power-normalized field and its scale carried physical units. Here the parameter is the amount seen by the reader, not laboratory time. Using the same mathematical functional on both is the hypothesis under test.

## Exact anchors with vanishing cost

Choose distinct settings $\theta_i$ and target angles $y_i$. The real trigonometric polynomial

$$
g_M(\theta)=\sum_{n=1}^M\cos(n\theta)/n,\quad
G_{ij}=g_M(\theta_i-\theta_j),\quad
f(\theta)=\sum_i (G^{-1}y)_i g_M(\theta-\theta_i)
$$

interpolates those angles for large enough $M$. Indeed the diagonal is the diverging harmonic sum and the off-diagonal entries stay bounded by summation by parts. With $F=(\cos f,\sin f)$, the chord is at most the absolute angular difference. The kernel formula gives

$$
E(F)\le E(f)=\tfrac12 y^\top G^{-1}y\longrightarrow0 .
$$

Take $t=0,.1,.8,1$ and $y=(0,0,\pi/2,\pi/2)$. The same smooth device reports the full input on $(0,0,1)$ and the largest on $(.1,.1,.8)$, for every assignment to the lamps. [55H's two-step price](twosteps-proof.md) on the latter stays $10/7$. The first harmonic price has infimum zero for either experiment, unattainable because a continuous zero-cost response is constant. At any fixed off-grid position the interpolating angle tends to zero. There is no uniform bandwidth or speed bound. This is an explicit application of [known critical point capacity](pinmeter-protocol.md).

## What monotonicity changes

For the split with repeated input $.1$, perfect reports in the replacement model require the $.8$ lamp to report and the $.1$ lamps to stay dark. This follows from the unit contrast of the identical pair in [55G](sparefringe-proof.md). If the report probability is nondecreasing, the arcs with $t\in[0,.1]$ and $[.8,1]$ now have to be dark and bright throughout. Any two unit columns on opposite arcs are orthogonal. In the double integral their squared distance is two and the denominator is at most four. Counting both orders gives $E(F)\ge(.1/2)(.2/2)=.005$. More generally this argument gives $l(1-h)/4$ on $(l,l,h)$ with $0<l<h<1$. It is a coarse bound restricted to this case.

For whole delivery monotonicity still permits cost tending to zero. Let $M$ be even, $H=\sum_{n\le M,\ n\ {\rm odd}}1/n$, and set

$$
f(\theta)=\frac\pi4\left(1-\frac1H\sum_{n\le M,\ n\ {\rm odd}}\frac{\cos(n\theta)}n\right).
$$

The endpoint angles are zero and $\pi/2$. On $(0,\pi)$ the derivative is $\pi\sin^2(M\theta/2)/(4H\sin\theta)\ge0$. Thus the yes probability is monotone while $E(F)\le \pi^2/(32H)\to0$.

For a failed shortcut take $B=(z+r)/(1+rz)$ on $z=e^{i\theta}$ and $r=1-1/M$. The column $F=((1+B)/2,(1-B)/2)$ is normalized, has the required empty and full readings, and concentrates its turn near $\pi$. Its positive coefficients for $B$ are $(1-r^2)(-r)^{n-1}$. Hence $E(B)=1$ and $E(F)=1/2$ for all $M$. The single compressed turn retains its cost.

A condition on response throughout a finite interval, a speed limit or a rule for composing increments of action would change the premise. The point-only experiment provides none of them.
