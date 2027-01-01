# 80F · Sixty degrees is a limit

[Index](README.md) · [Prior work and test design](smoothturn-protocol.md) · [Program](smoothturn.py) · [Data](smoothturn-data.csv) · [Quadrature](smoothturn-quad.csv) · [Trajectory checks](smoothturn-trials.csv) · [Refinement](smoothturn-refine.csv) · [Speed](smoothturn-speed.csv) · [Replay](README.md#replay)

**There is a shortest required angle, yet no smooth motion that achieves it.** In this model any smooth reset that makes two balanced answers independent costs strictly more than 60°. We can get arbitrarily close. A simple rigid turn costs 90°.

Imagine marking alternate narrow strips of longitude. Push the equator north in one strip and south in the next. Near the ends of the strips let the motion turn sideways to keep the area covered evenly. Use the same sequence of controls in reverse order during the second half, keeping the sign of the motion. At the midpoint the two equators, one coming from the past and the other traced back from the future, have opposite ripples. The closer the ripples come to square steps, the less angular travel is wasted. The price is increasingly fine control of phase.

![At the middle, narrow regions of AB and BA alternate between AA and BB. Certified upper budgets approach sixty degrees as the number of repeated cells grows.](smoothturn.png)

This is a result about one private memory with a population threshold. It assumes exact uniform area on the sphere, balanced settings, no fresh random input inside the pair and two ideal binary readings. Ordinary independent quantum inputs give the required four equal rates immediately.

## Why the limiting cost is impossible for smooth motion

Let $L=\int\sup_s |v_t(s)|\,dt$ for a smooth area-preserving motion of the unit sphere, where speed uses its spherical metric. The [middle cap bound](middlecap.md) gives $L\ge\pi/3$. Suppose equality holds. At the instant the integrated budget reaches half, let $U$ be the transported first A hemisphere and $V$ the final A hemisphere pulled back to that instant. They are closed discs of area one half with smooth embedded boundaries.

Both contain the entire closed northern cap of colatitude at most $\pi/3$. Both avoid the open southern cap of the same radius. The caps each have area one quarter. Independence requires both AA and BB to have exactly that area. In the open annulus between the two caps, the interiors of $U,V$ therefore cannot overlap, and their union leaves no open gap. Indeed an open overlap or gap has positive area. Their boundaries in the annulus coincide locally with opposite inward normals. There must be some boundary in the annulus since each disc occupies half of its area.

Consider the part of $\partial U$ in that annulus. It is relatively open in the boundary circle. It cannot have a limit point on either rim. At a common point on the north rim both boundaries would be tangent to it and their inward normals would both point north because both contain the northern cap. At the south rim the same direction is forced by avoiding the southern cap. Continuity contradicts the opposite normals approaching from the annulus. Thus this part is also relatively closed in the boundary circle. Connectedness forces the entire circle to lie in the annulus. The same applies to $\partial V$. The circles then coincide everywhere and both discs contain the north pole, forcing the same interior side. This contradicts opposite sides in the annulus. The obstruction already holds for regular $C^1$ diffeomorphisms.

## A sequence approaching the bound

Use area coordinate $x=(1-s_z)/2$ and relative longitude $f$ in turns, as in [80C](fixedmenu.md). Write $w(x)=\sqrt{x(1-x)}$. The normalized area element is $dx\,df$ and the **unit sphere** metric is

$$
 d\ell^2=(dx/w)^2+(4\pi w\,df)^2.
$$

For $0<e<1$ use a unit-period, zero-mean function and its periodic primitive

$$
 g(z)=\frac{\sin(2\pi z)}{\sqrt{e^2+\sin^2(2\pi z)}},\qquad
 B(z)=-\frac1{2\pi}\arcsin\frac{\cos(2\pi z)}{\sqrt{1+e^2}} .
$$

Then $B'=g$, $|B|\le1/4$, $|g|\le1$. Substituting the cosine on each half-period gives $c=\int_0^1|g|=2\arctan(1/e)/\pi>1/2$. Put $D=1/(4c)<1/2$, $a=\arcsin(2D)$ and choose a collar width $0<h<1/2-D$ and an integer $n\ge1$.

On the first half, parameter $b$ runs from 0 to $a$, with $d=(\sin b)/2$. Take a cutoff $\chi_d(x)$ equal to one on $|x-.5|\le d$, falling smoothly to zero over additional width $h$ on either side, with $|\chi_d'|\le2/h$. Explicitly take $\chi_d=1-S((|x-.5|-d)/h)$, with step $S(t)=0,1$ outside the transition and

$$
 S(t)=\tfrac12[1+\tanh(2u/(1-u^2))],\qquad u=2t-1,\qquad 0<t<1.
$$

All endpoint derivatives vanish. The bound $S'\le2$ follows by $\cosh^2 y\ge1+y^2$. Use the Hamiltonian for normalized area

$$
 H_b(x,f)=\frac{\cos b}{2n}\,\chi_d(x)B(nf),
 \qquad (\dot x,\dot f)=(\partial_f H_b,-\partial_x H_b).
$$

It is smooth across the longitude seam and zero in neighborhoods of the poles. On the plateau the equator evolves to $x=.5+d\,g(nf)$ at unchanged longitude, directly by integration. It remains in the plateau, so this solution is exact. The north pole stays fixed and the first A region lies on the north side of this graph.

On the second half play the Hamiltonians in reverse order **with the same sign**, so the backwards evolution of the final equator uses the negative of the first-half field. It gives the opposite graph $.5-Dg(nf)$ at the midpoint. Smooth time schedules can run both stages with rates flat at their ends, multiplying each Hamiltonian by the positive traversal rate. This leaves the paths and integrated cost unchanged. The overlap is exactly

$$
 \int_0^1(.5-D|g(nf)|)\,df=.5-Dc=.25.
$$

Thus each finite construction gives exact independence. It is the required travel budget that converges. A literal time inverse would give AA equal to .5.

## Cost of the entire field

Inside the support $w^2\ge 1/4-(d+h)^2$. Also $(\cos(b)/2)^2=1/4-d^2$. The radial speed squared is bounded by $(1/4-d^2)/(1/4-(d+h)^2)$, increasing with $d$. The sideways speed is at most $\pi/(2nh)$ by the cutoff derivative bound. Hence

$$
 L\le 2a\sqrt{\frac{1/4-D^2}{1/4-(D+h)^2}
                     +\frac{\pi^2}{4n^2h^2}}.
$$

Taking $e,h\downarrow0$ and $nh\to\infty$ proves that the infimum is $\pi/3$. With maximum allowed speed $\Omega$, any duration strictly exceeding $\pi/(3\Omega)$ is possible in this unrestricted class by slowing and reparametrizing a sufficiently good construction. To see this, use a smooth positive majorant of the continuous maximum speed whose integral lies below the available angular budget, then run its accumulated integral uniformly. Equality remains impossible. No acceleration or spatial derivative limit has been imposed.

## Attempts to break the construction

Run `python3 -B LocalExchange/smoothturn.py` in the [replay environment](README.md#replay), seed 80006. The program records both the exact midpoint geometry and trajectories integrated independently using the full Hamiltonian equations.

* The conservative ceiling falls from 96.37° at 128 cells to 72.24° or less at 512, 65.28° or less at 2,048 and 60.146° or less at 2,097,152. Both the waveform and collar also change. These are sufficient budgets, not lower bounds at those cell counts. Millions of prescribed variations are a substantial physical cost. No such device has been established.
* Keeping $D=.25$ while smoothing with $e=.25$ gives AA .28899. The duration correction is necessary. For the compensated case the finest 32,768-cell periodic quadrature differs from .25 by at most $1.26\cdot10^{-7}$. Direct sampling uses 200,000 points shared across designs. The finest-strip cases use the analytic boundary, without integrating millions of separate cells.
* For $e=.25,h=.1,n=128$ the independent forward integration uses the periodic variable $z=nf$. Among 24,000 uniformly drawn initial points, 6,061 yielded AA, or .25254. Dropping the sideways term gave .35775 and maximum final radial CDF error .1260. It violates incompressibility. Keeping just one repeated cell raised the largest sampled field speed above 13 in parameter units. Ignoring the return motion would have hidden that cost.
* On 3,072 other points, changing 48 to 96 Runge–Kutta steps per half changed coordinates by as much as .000603, outside tolerance. Going to 192 reduced the change below .000029. Reversal error at 192 was below $.00000060$. The direct count used 96 steps, with finite sample and integration errors distinct. The exact overlap is proved by the boundary calculation.

**Decision.** The bound in [80E](middlecap.md) is the sharp infimum for one smooth balanced reset. The same conditional rejection design still applies. The extra structure needed for near-minimal motion weakens an explanation based on distance alone. The next question is whether a calibrated limit on the stretching of the memory sets a strictly larger, measurable travel requirement.
